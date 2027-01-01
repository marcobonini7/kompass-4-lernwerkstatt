#!/usr/bin/env python3
"""Validate and render original practice tests; keep licensed originals byte-identical."""
import argparse
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
import hashlib
import json
import math
from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]


def dec(value):
    try:
        d = Decimal(str(value))
    except InvalidOperation as error:
        raise ValueError('Punkte und Zeiten müssen Zahlen sein.') from error
    if not d.is_finite():
        raise ValueError('Punkte und Zeiten müssen endlich sein.')
    return d


def cube_net_valid(cells):
    cells = {tuple(p) for p in cells}
    if len(cells) != 6 or any(len(p) != 2 for p in cells):
        return False
    neg = lambda t: tuple(-v for v in t)
    start = next(iter(cells))
    seen = {start: ((1, 0, 0), (0, 1, 0), (0, 0, 1))}
    queue = [start]
    for x, y in queue:
        u, v, n = seen[(x, y)]
        transforms = [(1, 0, (neg(n), v, u)), (-1, 0, (n, v, neg(u))),
                      (0, 1, (u, neg(n), v)), (0, -1, (u, n, neg(v)))]
        for dx, dy, orient in transforms:
            target = (x + dx, y + dy)
            if target not in cells:
                continue
            if target in seen and seen[target] != orient:
                return False
            if target not in seen:
                seen[target] = orient
                queue.append(target)
    return len(seen) == 6 and len({o[2] for o in seen.values()}) == 6


def right_view(heights):
    if not heights or not heights[0] or len({len(r) for r in heights}) != 1:
        raise ValueError('Rechteckigen Höhenplan angeben.')
    if any(not isinstance(v, int) or v < 0 for row in heights for v in row):
        raise ValueError('Nichtnegative ganzzahlige Stapelhöhen verwenden.')
    # Rows are explicitly ordered front to back in the task and the answer.
    return [max(row) for row in heights]


def validate(data):
    subject = data.get('subject')
    if subject not in ('Deutsch', 'Mathematik'):
        raise ValueError('Fach muss Deutsch oder Mathematik sein.')
    blueprint = json.loads((ROOT / 'references/volltest-vorlagen.json').read_text(encoding='utf-8'))[subject]
    tasks = data.get('tasks', [])
    if len(tasks) != len(blueprint['tasks']):
        raise ValueError('Der Volltest hat nicht die erwartete Aufgabenzahl.')
    if [t.get('id') for t in tasks] != list(range(1, len(tasks) + 1)):
        raise ValueError('Aufgabennummern müssen fortlaufend und eindeutig sein.')
    for task, spec in zip(tasks, blueprint['tasks']):
        if task.get('pattern') != spec['pattern']:
            raise ValueError(f'Aufgabe {task["id"]}: Aufgabenmuster passt nicht zur Vorlage.')
        if dec(task.get('points', 0)) != dec(spec['points']):
            raise ValueError(f'Aufgabe {task["id"]}: Punkte stimmen nicht mit Vorlage überein.')
        if dec(task.get('minutes', 0)) != dec(spec['minutes']):
            raise ValueError(f'Aufgabe {task["id"]}: Zeit passt nicht zur Vorlage.')
        if not task.get('prompt') or not task.get('solution') or not task.get('rubric'):
            raise ValueError(f'Aufgabe {task["id"]}: Aufgabe, Lösung und Rubrik erforderlich.')
        criteria = task['rubric']
        if any(not r.get('criterion') or dec(r.get('points', 0)) <= 0 for r in criteria):
            raise ValueError('Jedes Bewertungskriterium braucht einen Text und positive Punkte.')
        if sum((dec(r['points']) for r in criteria), Decimal(0)) != dec(task['points']):
            raise ValueError(f'Aufgabe {task["id"]}: Teilpunkte summieren sich nicht zum Maximum.')
        figure = task.get('figure')
        if figure and figure.get('type') not in ('polygons', 'grid', 'net', 'cubes'):
            raise ValueError('Unbekannter Grafiktyp.')
        if task['pattern'] in ('M13', 'M14', 'M15', 'M16', 'M17', 'M18') and not figure:
            raise ValueError('Eine Geometrieaufgabe braucht eine tatsächliche Grafik.')
        if task['pattern'] == 'M18':
            proof = task.get('net_check')
            if not proof or not cube_net_valid(proof.get('complete_cells', [])):
                raise ValueError('Gültige vollständige Netzkonstruktion als net_check angeben.')
            base = {tuple(p) for p in figure.get('cells', [])}
            complete = {tuple(p) for p in proof['complete_cells']}
            if len(base) != 5 or not base < complete:
                raise ValueError('Die fünf dargestellten Flächen passen nicht zum geprüften Netz.')
        if task['pattern'] == 'M17' and 'height_map' in task:
            if right_view(task['height_map']) != task.get('right_view'):
                raise ValueError('Die geprüfte rechte Ansicht passt nicht zum Höhenplan.')
    total = sum((dec(t['points']) for t in tasks), Decimal(0))
    minutes = sum((dec(t['minutes']) for t in tasks), Decimal(0))
    for key in ('reading_minutes', 'review_minutes'):
        if dec(data.get(key, -1)) != dec(blueprint[key]):
            raise ValueError('Lese- oder Kontrollzeit stimmt nicht mit der Vorlage überein.')
        minutes += dec(data[key])
    if total != 40 or minutes != 45 or data.get('duration_minutes') != 45:
        raise ValueError('Der Volltest muss 40 Punkte und 45 geplante Minuten haben.')
    if data.get('reference_year') != 2025:
        raise ValueError('Diese Vorlage ist auf 2025 bezogen; spätere Referenz bewusst überarbeiten.')
    if subject == 'Deutsch' and not data.get('reading_lines'):
        raise ValueError('Ein Deutsch-Volltest benötigt feste Lesetextzeilen.')
    return {'subject': subject, 'tasks': len(tasks), 'max_points': str(total),
            'planned_minutes': str(minutes), 'time_validated_with_children': False}


def score(data, earned, missing_zero=False, exclude=()):
    validate(data)
    if not isinstance(earned, dict):
        raise ValueError('Erreichte Punkte als Zuordnung von Aufgabennummern angeben.')
    expected = {str(t['id']): dec(t['points']) for t in data['tasks']}
    if set(earned) - set(expected):
        raise ValueError('Unbekannte Aufgabennummer in der Auswertung.')
    omitted = set(exclude)
    if omitted - set(expected):
        raise ValueError('Unbekannte Aufgabennummer beim Ausschluss.')
    expected = {key: value for key, value in expected.items() if key not in omitted}
    if not expected:
        raise ValueError('Nicht alle Aufgaben dürfen ausgeschlossen werden.')
    earned = {key: value for key, value in earned.items() if key not in omitted}
    points = Decimal(0)
    for key, value in earned.items():
        value = dec(value)
        if not 0 <= value <= expected[key]:
            raise ValueError('Erreichte Punkte müssen zwischen 0 und Aufgabenmaximum liegen.')
        points += value
    missing = sorted(set(expected) - set(earned), key=int)
    maximum = sum(expected.values(), Decimal(0))
    result = {'earned_so_far': str(points), 'max_points': str(maximum),
              'pending_tasks': missing, 'official_result': False,
              'excluded_tasks': sorted(omitted, key=int)}
    if not missing or missing_zero:
        result['percent'] = str((points / maximum * 100).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP))
        result['missing_counted_as_zero'] = bool(missing)
    else:
        result['percent'] = None
        result['message'] = 'Offene Aufgaben zuerst bewerten; noch kein abschließender Prozentwert.'
    return result


def render(data, outdir):
    result = validate(data)
    from reportlab.lib import colors
    from reportlab.lib.enums import TA_LEFT
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.units import mm
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Flowable, KeepTogether, Table, TableStyle
    from xml.sax.saxutils import escape
    font = next((p for p in [Path('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'),
                            Path('/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf')]
                 if p.exists()), None)
    if font:
        pdfmetrics.registerFont(TTFont('Werkstatt', str(font)))
        face = 'Werkstatt'
    else:
        face = 'Helvetica'
    normal = ParagraphStyle('Normal', fontName=face, fontSize=11, leading=16, spaceAfter=5,
                            alignment=TA_LEFT)
    small = ParagraphStyle('Small', parent=normal, fontSize=9, leading=12)
    heading = ParagraphStyle('Heading', parent=normal, fontSize=16, leading=21, spaceAfter=12)
    taskstyle = ParagraphStyle('Task', parent=normal, fontSize=11, leading=16, spaceBefore=5)
    def para(text, style=normal):
        return Paragraph(escape(str(text)).replace('\n', '<br/>'), style)

    class Figure(Flowable):
        def __init__(self, spec):
            Flowable.__init__(self)
            self.spec = spec
            self.width = 170 * mm
            self.height = min(float(spec.get('height_mm', 52)), 95) * mm
        def draw(self):
            c = self.canv
            s = float(self.spec.get('scale', 14))
            kind = self.spec['type']
            c.setFont(face, 9)
            c.setLineWidth(0.8)
            if kind == 'polygons':
                for shape in self.spec['shapes']:
                    points = shape['points']
                    dx, dy = shape.get('offset', [0, 0])
                    p = c.beginPath()
                    p.moveTo(10 + (points[0][0] + dx) * s, 12 + (points[0][1] + dy) * s)
                    for x, y in points[1:]: p.lineTo(10 + (x + dx) * s, 12 + (y + dy) * s)
                    p.close()
                    c.setFillColor(colors.HexColor(shape.get('fill', '#eeeeee')))
                    c.drawPath(p, stroke=1, fill=1)
                    if shape.get('label'):
                        c.setFillColor(colors.black)
                        c.drawString(10 + dx * s, 2 + dy * s, shape['label'])
            elif kind in ('grid', 'net'):
                cells = self.spec['cells']
                candidates = self.spec.get('candidates', [])
                allcells = [p[:2] for p in cells] + [p[:2] for p in candidates]
                minx = min(p[0] for p in allcells)
                miny = min(p[1] for p in allcells)
                for i, cell in enumerate(cells):
                    x, y = cell[:2]
                    px, py = 20 + (x - minx) * s, 18 + (y - miny) * s
                    c.setFillColor(colors.HexColor('#eeeeee'))
                    c.rect(px, py, s, s, stroke=1, fill=1)
                    if len(cell) > 2:
                        c.setFillColor(colors.black)
                        c.drawCentredString(px + s / 2, py + s / 2 - 3, str(cell[2]))
                for x, y, label in candidates:
                    c.setFillColor(colors.black)
                    c.setDash(3, 2)
                    c.rect(20 + (x - minx) * s, 18 + (y - miny) * s, s, s, stroke=1, fill=0)
                    c.setDash()
                    c.drawCentredString(20 + (x - minx + .5) * s,
                                       18 + (y - miny + .5) * s - 3, str(label))
            elif kind == 'cubes':
                heights = self.spec['heights']
                origin = self.width / 2
                def project(x, y, z): return (origin + (x - y) * s, 12 + (x + y) * s * .5 + z * s)
                cubes = [(x, y, z) for y, row in enumerate(heights)
                         for x, h in enumerate(row) for z in range(h)]
                for x, y, z in sorted(cubes, key=lambda v: (-v[0]-v[1], v[2])):
                    faces = [([(x,y,z),(x+1,y,z),(x+1,y,z+1),(x,y,z+1)], '#cccccc'),
                             ([(x,y,z),(x,y+1,z),(x,y+1,z+1),(x,y,z+1)], '#eeeeee'),
                             ([(x,y,z+1),(x+1,y,z+1),(x+1,y+1,z+1),(x,y+1,z+1)], '#ffffff')]
                    for pts, color in faces:
                        xy = [project(*p) for p in pts]
                        path = c.beginPath(); path.moveTo(*xy[0])
                        for p in xy[1:]: path.lineTo(*p)
                        path.close(); c.setFillColor(colors.HexColor(color)); c.drawPath(path, stroke=1, fill=1)
                c.setFillColor(colors.black)
                c.drawString(5, 0, 'Vorne: Reihe 1. Rechts: von rechts auf das Gebäude blicken.')
            c.setFillColor(colors.black)

    class AnswerLines(Flowable):
        def __init__(self, count):
            Flowable.__init__(self)
            self.count = count
            self.width = 170 * mm
            self.height = max(1, count) * 7 * mm
        def draw(self):
            self.canv.setStrokeColor(colors.HexColor('#bbbbbb'))
            self.canv.setLineWidth(.35)
            for i in range(self.count):
                y = self.height - (i + 1) * 7 * mm + 3
                self.canv.line(0, y, self.width, y)
            self.canv.setStrokeColor(colors.black)

    def footer(c, doc):
        c.setFont(face, 7)
        c.setFillColor(colors.HexColor('#555555'))
        c.drawString(18 * mm, 12 * mm, 'Kompass 4 Lernwerkstatt | eigene Übung, nicht amtlich | CC BY-NC-SA 4.0*')
        c.drawRightString(192 * mm, 12 * mm, str(doc.page))
    outdir = Path(outdir); outdir.mkdir(parents=True, exist_ok=True)
    stem = data['subject'] + '_Uebungstest_45_Minuten'
    paths = []
    for solutions in (False, True):
        path = outdir / (stem + ('_Loesungen.pdf' if solutions else '.pdf'))
        doc = SimpleDocTemplate(str(path), pagesize=A4, rightMargin=18*mm, leftMargin=18*mm,
                                topMargin=17*mm, bottomMargin=20*mm, title=stem,
                                author='Kompass 4 Lernwerkstatt')
        story = [para(data['subject'] + (' - Lösungen und Bewertung' if solutions else ' - Übungstest'), heading),
                 para('45 Minuten | 40 Übungspunkte | Orientierung: Vorlage 2025, Zusatzreferenz 2026', small),
                 para('Eigene, inoffizielle Übung. Zeitbedarf ist geschätzt; keine amtliche Ergebnisprognose.', small)]
        if not solutions:
            story += [para('Name: ____________________________   Datum: ______________', small),
                      para('Bearbeite die Aufgaben selbstständig. Du darfst Aufgaben überspringen und später zurückkehren. Plane am Ende Zeit zum Kontrollieren ein.'), Spacer(1, 5*mm)]
            if data.get('reading_lines'):
                story.append(para(data.get('reading_title', 'Lesetext'), heading))
                story += [para(f'{i:02d}  {line}', normal) for i, line in enumerate(data['reading_lines'], 1)]
                story.append(PageBreak())
        else:
            story += [para('Jedes Kriterium unabhängig bewerten; sinngemäße Antworten und andere richtige Lösungswege anerkennen. Keine Minuspunkte. Folgefehler nicht mehrfach bestrafen. Nicht bearbeitet = 0, erst wenn die Bearbeitung beendet ist.'),
                      para('Prozent = erreichte Punkte / erreichbare Punkte × 100. Ohne Ausschlüsse: 30 / 40 = 75 %. Fehlerhafte Aufgaben aus beiden Summen streichen. Kein amtlicher Noten- oder Empfehlungsschlüssel.'), Spacer(1, 4*mm)]
            rows = [['Aufgabe', 'Maximalpunkte', 'Erreichte Punkte', 'Streichen']]
            rows += [[str(t['id']), str(t['points']), '', ''] for t in data['tasks']]
            rows += [['Summe gültiger Aufgaben', '', '', ''],
                     ['Prozent', 'Erreicht / erreichbar × 100', '', '']]
            table = Table(rows, colWidths=[54*mm, 52*mm, 33*mm, 23*mm], repeatRows=1)
            table.setStyle(TableStyle([('FONTNAME',(0,0),(-1,-1),face),
                                      ('FONTSIZE',(0,0),(-1,-1),9),
                                      ('GRID',(0,0),(-1,-1),.4,colors.HexColor('#aaaaaa')),
                                      ('BACKGROUND',(0,0),(-1,0),colors.HexColor('#eeeeee')),
                                      ('TOPPADDING',(0,0),(-1,-1),3),
                                      ('BOTTOMPADDING',(0,0),(-1,-1),3)]))
            story += [table, PageBreak()]
        for task in data['tasks']:
            unit = 'Punkt' if dec(task['points']) == 1 else 'Punkte'
            block = [para(f'Aufgabe {task["id"]}   ({task["points"]} {unit})', taskstyle)]
            if solutions:
                block += [para(task['solution'])]
                block += [para(f'{r["points"]} P: {r["criterion"]}', small) for r in task['rubric']]
            else:
                block += [para(task['prompt'])]
                if task.get('figure'): block.append(Figure(task['figure']))
                block.append(AnswerLines(int(task.get('answer_lines', 2))))
            block.append(Spacer(1, 3*mm))
            story.append(KeepTogether(block))
        story += [Spacer(1, 5*mm), para('* Soweit geschützte Projektbestandteile enthalten sind. Lizenz: https://creativecommons.org/licenses/by-nc-sa/4.0/ . Unabhängige KI-Ausgaben sind nicht automatisch insgesamt geschützt oder lizenzpflichtig.', small)]
        doc.build(story, onFirstPage=footer, onLaterPages=footer)
        paths.append(str(path))
    return {**result, 'files': paths}


def original(year, subject, outdir):
    manifest = json.loads((ROOT / 'assets/originale.json').read_text(encoding='utf-8'))
    entry = next((e for e in manifest['tests'] if e['year'] == year and e['subject'] == subject), None)
    if not entry or not entry.get('file'):
        raise ValueError('Original-PDF noch nicht im Paket vorhanden; keine Ersatzdatei erfinden.')
    if entry.get('redistribution') != 'permitted':
        raise ValueError('Keine Weitergabeerlaubnis nachgewiesen; öffentlichen Quellenlink anbieten.')
    source = (ROOT / entry['file']).resolve()
    if ROOT.resolve() not in source.parents:
        raise ValueError('Ungültiger interner Dateipfad.')
    evidence_url = entry.get('public_license_evidence_url', entry['license_evidence_url'])
    if not source.exists():
        return {
            'status': 'source_only',
            'title': entry['title'],
            'publisher': entry['publisher'],
            'license': entry['license'],
            'license_url': entry['license_url'],
            'source_evidence_url': evidence_url,
            'verified_download_url': entry.get('verified_download_url'),
            'message': 'Originaldatei nicht installiert. Nur den belegten Quellenhinweis anbieten.',
        }
    if hashlib.sha256(source.read_bytes()).hexdigest() != entry['sha256']:
        raise ValueError('Die Originaldatei stimmt nicht mit der gespeicherten Prüfsumme überein.')
    target = Path(outdir); target.mkdir(parents=True, exist_ok=True)
    dest = target / source.name
    shutil.copyfile(source, dest)
    if hashlib.sha256(dest.read_bytes()).hexdigest() != entry['sha256']:
        raise ValueError('Die ausgegebene Kopie ist nicht bytegleich mit dem Original.')
    note = target / (source.stem + '_Quellen_und_Lizenz.txt')
    note.write_text('\n'.join([entry['title'], 'Herausgeber/Rechtehinweis: ' + entry['publisher'],
                              'Quelle: ' + entry['source_url'], 'Downloadquelle: ' + entry['download_url'],
                              entry.get('source_note', 'Offizielle Quelle; Jahrgang nach Deckblatt.'),
                              'Lizenz: ' + entry['license'],
                              'Lizenznachweis: ' + evidence_url,
                              'Datei unverändert. Keine Unterstützung oder Anerkennung dieses Projekts durch den Herausgeber behauptet.',
                              'Keine neue Lizenz durch die Lernwerkstatt. Keine Punkte, Lösungen, Logos oder Titelseiten in das Original eingefügt.',
                              'SHA-256: ' + entry['sha256']]) + '\n', encoding='utf-8')
    return {'file': str(dest), 'attribution_file': str(note), 'unchanged': True, 'entry': entry}


def main():
    parser = argparse.ArgumentParser(description='Eigene Übungstests prüfen, auswerten und als PDF erstellen.')
    sub = parser.add_subparsers(dest='command', required=True)
    helps = {'validate': 'Volltest prüfen', 'render': 'Getrennte PDFs erzeugen',
             'score': 'Übungspunkte auswerten'}
    for command, help_text in helps.items():
        p = sub.add_parser(command, help=help_text)
        p.add_argument('input', help='Pfad zum Testdatensatz als JSON')
        if command == 'render': p.add_argument('--outdir', required=True)
        if command == 'score':
            p.add_argument('--earned', required=True)
            p.add_argument('--missing-zero', action='store_true')
            p.add_argument('--exclude', action='append', default=[], metavar='AUFGABE')
    p = sub.add_parser('original')
    p.add_argument('year', type=int); p.add_argument('subject', choices=['Deutsch', 'Mathematik'])
    p.add_argument('--outdir', required=True)
    args = parser.parse_args()
    if args.command == 'original':
        result = original(args.year, args.subject, args.outdir)
    else:
        data = json.loads(Path(args.input).read_text(encoding='utf-8'))
        if args.command == 'validate': result = validate(data)
        elif args.command == 'render':
            try:
                result = render(data, args.outdir)
            except ModuleNotFoundError as error:
                if error.name != 'reportlab':
                    raise
                raise ValueError('ReportLab fehlt. PDF-Erstellung nicht möglich. '
                                 'Eine druckfreundliche Textfassung ohne Download anbieten.') from error
        else: result = score(data, json.loads(Path(args.earned).read_text(encoding='utf-8')), args.missing_zero, args.exclude)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError) as error:
        print('Fehler: ' + str(error), file=sys.stderr)
        raise SystemExit(2)
