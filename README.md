# Kompass 4 Lernwerkstatt

**Kostenlose Vorbereitung auf den Kompass-4-Test in Baden-Württemberg:** Übungen in Deutsch und Mathematik für die 4. Klasse, mit Lösungen zum Ausdrucken. Die Kompass 4 Lernwerkstatt ist ein unabhängiges, inoffizielles Angebot. Wer direkt loslegen möchte, findet die PDFs unter [Jetzt üben](#jetzt-üben--ohne-konto-und-ohne-installation).

## Was ist der Kompass-4-Test?

Kompass 4 ist eine Kompetenzmessung in der vierten Klasse. Sie erfasst den Leistungsstand in Deutsch und Mathematik und liefert eine Grundlage für die Beratung beim Übergang von der Grundschule auf eine weiterführende Schule (NAVi 4 BW). In Deutsch geht es etwa um Leseverstehen, Rechtschreibung und Sprachgebrauch; in Mathematik unter anderem um Rechnen, Geometrie und Größen. [Überblick und Aufgabenbereiche beim IBBW](https://ibbw-bw.de/%2CLde_DE/Startseite/Pruefungen%2B_%2BLernstandserhebungen/Kompass%2B4%2B_%2BKonzeption)

Baden-Württemberg bot Kompass 4 [im Schuljahr 2023/2024 erstmals freiwillig an](https://www.baden-wuerttemberg.de/de/service/presse/pressemitteilung/pid/land-staerkt-beratungsgrundlage-bei-grundschulempfehlung). Seit **2024/2025** ist die Teilnahme an den öffentlichen Grundschulen des Landes verpflichtend. Für Schulen in freier Trägerschaft gelten je nach Anerkennung [unterschiedliche Regeln](https://km.baden-wuerttemberg.de/de/schule/schulartuebergreifend/faq-bildungsreform). Kompass 4 ist kein bundesweit einheitlicher Test. [Deutsche Schulen im Ausland](https://ibbw-bw.de/,Lde/Startseite/Pruefungen+_+Lernstandserhebungen/Kompass+4) können teilnehmen, wenn sie nach dem Bildungsplan Baden-Württembergs unterrichten.

## Für wen ist die Lernwerkstatt gedacht?

Vor allem für Familien mit einem Kind in der 4. Klasse, die zu Hause üben möchten, ohne erst Aufgaben zusammensuchen oder ein Heft kaufen zu müssen. Die getrennten Lösungsblätter helfen Eltern und anderen Bezugspersonen, Antworten und Rechenwege gemeinsam mit dem Kind zu besprechen. Für Familien, die sich erst im baden-württembergischen Schulsystem orientieren, und für mehrsprachige Familien gibt es einen einfachen Einstieg: Die Aufgaben bleiben auf Deutsch, Erklärungen für Erwachsene können im KI-Chat auch in einer anderen Sprache angefragt werden.

Auch Lehrkräfte, Lernbegleitungen und Familien außerhalb Baden-Württembergs können die Blätter als zusätzliche Übungen für Klasse 4 nutzen. Für den Einstieg reichen ein paar Aufgaben zu einem Thema. Wer den Ablauf kennenlernen möchte, kann einen ganzen Übungstest bearbeiten. Die Punkte helfen beim Besprechen; sie sind keine Vorhersage des amtlichen Ergebnisses oder der Grundschulempfehlung.

## Jetzt üben – ohne Konto und ohne Installation

| Fach | Aufgabenblatt | Lösungen für Erwachsene |
| --- | --- | --- |
| Deutsch | [Deutsch-Volltest (PDF)](https://github.com/marcobonini7/kompass-4-lernwerkstatt/releases/download/v0.4.0-beta.1/Deutsch_Uebungstest_45_Minuten.pdf) | [Deutsch-Lösungen (PDF)](https://github.com/marcobonini7/kompass-4-lernwerkstatt/releases/download/v0.4.0-beta.1/Deutsch_Uebungstest_45_Minuten_Loesungen.pdf) |
| Mathematik | [Mathe-Volltest (PDF)](https://github.com/marcobonini7/kompass-4-lernwerkstatt/releases/download/v0.4.0-beta.1/Mathematik_Uebungstest_45_Minuten.pdf) | [Mathe-Lösungen (PDF)](https://github.com/marcobonini7/kompass-4-lernwerkstatt/releases/download/v0.4.0-beta.1/Mathematik_Uebungstest_45_Minuten_Loesungen.pdf) |

Die Blätter sind eigene Übungen, keine amtlichen Kompass-4-Tests. Die 45 Minuten sind ein Richtwert; beim Üben ist kein Zeitlimit nötig.

## Eigene Übungen mit einem normalen KI-Chat

Diesen Starttext kopieren und das Thema ersetzen. Dafür muss kein Skill installiert sein:

```text
Erstelle sechs eigene, kurze Übungsaufgaben für Klasse 4 zum Thema [z. B. Stellenwerte].
Schreibe auf Deutsch und zeige zuerst nur die Aufgaben. Gib danach getrennt
Lösungen und kurze Erklärungen für Erwachsene aus. Prüfe jede Lösung und nenne
bei Bedarf Teilpunkte. Verwende keine Aufgaben aus amtlichen Originaltests.
```

Das ist eine Textanleitung, kein installiertes Werkzeug. Rechenwege und Lösungen vor dem Einsatz kurz gegenprüfen. Keine persönlichen Daten von Kindern eingeben.

## Skill herunterladen und installieren

[Kompass-4-Skill als ZIP](https://github.com/marcobonini7/kompass-4-lernwerkstatt/releases/download/v0.4.0-beta.1/kompass-4-skill.zip) herunterladen und entpacken. Den vollständigen Ordner `skills/kompass-4-lernwerkstatt` mit seinen Unterordnern verwenden:

| Client | Installation und Stand |
| --- | --- |
| Hermes | Den übergeordneten Ordner `skills` einbinden (siehe unten). Das Laden aus dem ZIP ist getestet. |
| Claude Code | `kompass-4-lernwerkstatt` nach `~/.claude/skills/` kopieren. In einer frischen Sitzung `/kompass-4-lernwerkstatt` aufrufen. Dieser Client wurde mit dem Paket noch nicht praktisch getestet. |
| OpenAI Codex | Den Ordner nach `~/.agents/skills/` kopieren oder in `.agents/skills/` eines Projekts ablegen. In einer frischen Sitzung über `$kompass-4-lernwerkstatt` auswählen. Dieser Client wurde mit dem Paket noch nicht praktisch getestet. |
| ChatGPT im Browser | Noch kein installierbares ChatGPT-Plugin für diese Beta. Den Starttext oben verwenden. |

Der Download ist kostenlos. KI-Clients können eigene Tarife oder Nutzungslimits haben. Das Erstellen von PDFs im Client setzt Python mit ReportLab und die Möglichkeit zur Skriptausführung voraus. Für die fertigen PDFs oben ist das nicht nötig.

## Was der Skill anbietet

- Themenblätter und vollständige, eigene Testbeispiele: Mathematik 22, Deutsch 24 Aufgaben; je 40 eigene Übungspunkte und 45 geplante Minuten. Zeit und Schwierigkeit sind nicht empirisch kalibriert.
- Deutsche Kinderaufgaben und getrennte Lösungen; zusätzliche Erklärungen für Erwachsene auf Wunsch in einer anderen Sprache.
- Nachvollziehbare Teilpunkte und eine inoffizielle Auswertung. Offene Aufgaben sind nicht automatisch null; fehlerhafte Aufgaben lassen sich aus beiden Summen ausschließen.
- IBBW-Originale: Das portable Paket enthält **keine Original-PDFs**. Es nennt belegte Quellen. Wer ein rechtmäßig bezogenes, unverändertes PDF bereits besitzt, kann es lokal nach [Originalregister](skills/kompass-4-lernwerkstatt/assets/originale.json) ablegen. Das Werkzeug prüft die Prüfsumme und gibt es getrennt von eigenen Materialien aus.

## Lokal ausführen

Python 3.10 oder neuer; ReportLab wird für die PDF-Erstellung benötigt. Bei fehlender PDF-Laufzeit kann der Skill eine druckfreundliche Textfassung anbieten; das Kommando meldet den Grund und erzeugt keine Scheindateien.

Windows (PowerShell):

```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe skills/kompass-4-lernwerkstatt/scripts/testwerkzeug.py --help
```

Linux/macOS (Bash, Python ab 3.10):

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python skills/kompass-4-lernwerkstatt/scripts/testwerkzeug.py --help
```

Mit dem eingeschalteten Interpreter aus diesem Repository:

```bash
python skills/kompass-4-lernwerkstatt/scripts/testwerkzeug.py validate examples/deutsch.json
python skills/kompass-4-lernwerkstatt/scripts/testwerkzeug.py render examples/deutsch.json --outdir dist/pruefung
python skills/kompass-4-lernwerkstatt/scripts/testwerkzeug.py score examples/deutsch.json --earned examples/deutsch-punkte.json --exclude 2
python skills/kompass-4-lernwerkstatt/scripts/testwerkzeug.py original 2025 Deutsch --outdir dist/originale
```

## In Hermes nutzen

Den geprüften Ordner `skills` über `hermes config get skills.external_dirs --json` und `hermes config set skills.external_dirs '<vollständiges JSON-Array>'` einbinden: vorhandene Einträge behalten, absoluten Pfad zum entpackten `skills`-Ordner ergänzen. Eine frische Sitzung öffnen. Die Testumgebung bzw. das Profil muss den eingerichteten Python-Interpreter für PDF-Aufträge nutzen können. `hermes skills list --enabled-only` zeigt den Namen; den geladenen Pfad mit `skill_view` kontrollieren, falls ein gleichnamiger Skill installiert ist.

Beispiele:

- „Erstelle sechs Aufgaben zu Stellenwerten. Gib Aufgaben und Lösungen getrennt aus.“
- „Erstelle einen inoffiziellen Deutsch-Volltest mit eigenem Lesetext.“
- „Spiegami in italiano come aiutare un bambino; scrivi gli esercizi e le soluzioni per lui in tedesco.“

Keine Namen, Schulnoten, Fotos oder Schulunterlagen in einen Chat oder Fehlerbericht laden. Ein fremder KI-Dienst kann einen eigenen Tarif oder eigene Datenschutzbedingungen haben.

## Tests und Lizenzen

`python -m pip install -r requirements-test.txt` und `python -m pytest -q` aus dem Repo-Root. Der öffentliche Testlauf überspringt absichtlich sechs lokale Originaldateiprüfungen, wenn `KOMPASS_ORIGINALS_DIR` fehlt.

[Lizenzen](LICENSE.md): eigene Lernmaterialien unter CC BY-NC-SA 4.0; eigener Python-Code unter PolyForm Noncommercial 1.0.0. Nichtkommerzielles Nutzen, Kopieren, Anpassen und Weitergeben ist möglich. Für Bildungseinrichtungen gilt beim Code die Ausnahme des Lizenztexts unabhängig von ihrer Finanzierung. Nicht automatisch kommerziell nutzbar und keine OSI-Open-Source-Lizenz. IBBW-Originale werden nicht mitgeliefert und behalten ihre eigene Lizenz.
