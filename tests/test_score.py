import importlib.util
from pathlib import Path

import pytest

SKILL = Path(__file__).resolve().parents[1] / 'skills/kompass-4-lernwerkstatt'
SPEC = importlib.util.spec_from_file_location('testwerkzeug', SKILL / 'scripts/testwerkzeug.py')
TOOL = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(TOOL)


def test_ausgeschlossene_aufgabe_zaehlt_nirgends(deutsch):
    earned = {str(t['id']): t['points'] for t in deutsch['tasks']}
    first = deutsch['tasks'][0]
    result = TOOL.score(deutsch, earned, exclude=[str(first['id'])])
    expected = TOOL.dec(40) - TOOL.dec(first['points'])
    assert TOOL.dec(result['max_points']) == expected
    assert TOOL.dec(result['earned_so_far']) == expected
    assert result['pending_tasks'] == []
    assert result['excluded_tasks'] == ['1']
    assert result['percent'] == '100.0'



def test_unbekannter_ausschluss(deutsch):
    with pytest.raises(ValueError, match='beim Ausschluss'):
        TOOL.score(deutsch, {}, exclude=['999'])


def test_alle_ausgeschlossen(deutsch):
    with pytest.raises(ValueError, match='Nicht alle'):
        TOOL.score(deutsch, {}, exclude=[str(t['id']) for t in deutsch['tasks']])


def test_offen_ist_nicht_null(deutsch):
    result = TOOL.score(deutsch, {'1': '0.5'})
    assert result['percent'] is None
    assert len(result['pending_tasks']) == 23


def test_abgegeben_zaehlt_leer_als_null(deutsch):
    result = TOOL.score(deutsch, {'1': '0.5'}, missing_zero=True)
    assert result['percent'] == '1.3'
    assert result['missing_counted_as_zero'] is True


@pytest.mark.parametrize('bad', ['-0.5', '20', 'NaN', 'kein Wert'])
def test_erreichte_punkte_ausserhalb(deutsch, bad):
    with pytest.raises(ValueError):
        TOOL.score(deutsch, {'1': bad})


def test_unbekannte_id_in_punkten_bleibt_fehler(deutsch):
    with pytest.raises(ValueError, match='in der Auswertung'):
        TOOL.score(deutsch, {'999': 0}, exclude=['1'])
