import importlib.util
from pathlib import Path

import pytest

SPEC = importlib.util.spec_from_file_location('werkzeug', Path(__file__).resolve().parents[1] /
                                              'skills/kompass-4-lernwerkstatt/scripts/testwerkzeug.py')
assert SPEC and SPEC.loader
TOOL = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(TOOL)


def test_wuerfelnetz_gueltig():
    assert TOOL.cube_net_valid([(0, 0), (1, 0), (2, 0), (3, 0), (1, -1), (1, 1)])


def test_rechteck_ist_kein_wuerfelnetz():
    assert not TOOL.cube_net_valid([(0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (2, 1)])


def test_rechtsansicht_und_leserichtung():
    assert TOOL.right_view([[0, 2, 1], [3, 0, 1], [0, 0, 0]]) == [2, 3, 0]


def test_rechtsansicht_braucht_rechteck():
    with pytest.raises(ValueError, match='Rechteckig'):
        TOOL.right_view([[1, 0], [1]])
