import importlib.util
import json
from pathlib import Path

import pytest
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location('werkzeug', ROOT /
                                              'skills/kompass-4-lernwerkstatt/scripts/testwerkzeug.py')
assert SPEC and SPEC.loader
TOOL = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(TOOL)


def read_json(name):
    return json.loads((ROOT / 'examples' / f'{name}.json').read_text(encoding='utf-8'))


@pytest.mark.parametrize('fach,anzahl', [('mathematik', 22), ('deutsch', 24)])
def test_beispiel_vollstaendig_und_bewertbar(fach, anzahl):
    data = read_json(fach)
    result = TOOL.validate(data)
    assert (result['tasks'], result['max_points'], result['planned_minutes']) == (anzahl, '40', '45')
    assert result['time_validated_with_children'] is False
    score = TOOL.score(data, read_json(f'{fach}-punkte'))
    assert score['percent'] == '100.0' and score['official_result'] is False


@pytest.mark.parametrize('fach', ['mathematik', 'deutsch'])
def test_kinder_und_eltern_pdf_getrennt(fach, tmp_path):
    data = read_json(fach)
    result = TOOL.render(data, tmp_path)
    child, adult = map(Path, result['files'])
    assert child != adult and adult.name.endswith('_Loesungen.pdf')
    child_pdf, adult_pdf = PdfReader(child), PdfReader(adult)
    child_text, adult_text = ['\n'.join(page.extract_text() for page in pdf.pages)
                              for pdf in (child_pdf, adult_pdf)]
    assert 'Übungstest' in child_text
    assert 'Lösungen und Bewertung' in adult_text and 'Lösungen und Bewertung' not in child_text
    assert 'Summe gültiger Aufgaben' in adult_text
    assert 'Erreicht / erreichbar' in adult_text
    assert 'Summe / 40' not in adult_text
    canary = 'NUR IM PRÜF-LÖSUNGSPAPIER'
    data['tasks'][0]['solution'] = canary
    child, adult = map(Path, TOOL.render(data, tmp_path / 'probe')['files'])
    assert canary not in '\n'.join(page.extract_text() for page in PdfReader(child).pages)
    assert canary in '\n'.join(page.extract_text() for page in PdfReader(adult).pages)


def test_deutsch_lesetext_umfang():
    lines = read_json('deutsch')['reading_lines']
    assert 200 <= len(' '.join(lines).split()) <= 260
