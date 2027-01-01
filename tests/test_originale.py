import importlib.util
import json
import os
import shutil
from pathlib import Path

import pytest

SKILL = Path(__file__).resolve().parents[1] / 'skills/kompass-4-lernwerkstatt'
SPEC = importlib.util.spec_from_file_location('testwerkzeug', SKILL / 'scripts/testwerkzeug.py')
TOOL = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(TOOL)
ENTRIES = json.loads((SKILL / 'assets/originale.json').read_text(encoding='utf-8'))['tests']


@pytest.fixture
def skill_ohne_dateien(tmp_path, monkeypatch):
    root = tmp_path / 'skill'
    (root / 'assets/originals').mkdir(parents=True)
    shutil.copyfile(SKILL / 'assets/originale.json', root / 'assets/originale.json')
    monkeypatch.setattr(TOOL, 'ROOT', root)
    return root


def test_fehlende_pdf_liefert_quellenhinweis(skill_ohne_dateien, tmp_path):
    out = tmp_path / 'out'
    result = TOOL.original(2025, 'Deutsch', out)
    assert result['status'] == 'source_only'
    assert '2025' in result['title']
    assert '© IBBW' in result['publisher']
    assert result['source_evidence_url'].startswith('https://web.archive.org/web/20260817')
    assert result['verified_download_url'] is None
    assert not {'file', 'attribution_file'} & result.keys()
    assert not out.exists()


def test_unbekannter_jahrgang(skill_ohne_dateien, tmp_path):
    out = tmp_path / 'out'
    with pytest.raises(ValueError, match='nicht im Paket'):
        TOOL.original(2099, 'Mathematik', out)
    assert not out.exists()


def test_falscher_hash(skill_ohne_dateien, tmp_path):
    entry = ENTRIES[0]
    (skill_ohne_dateien / entry['file']).write_bytes(b'x')
    out = tmp_path / 'out'
    with pytest.raises(ValueError, match='Prüfsumme'):
        TOOL.original(entry['year'], entry['subject'], out)
    assert not out.exists()


def test_explizites_utf8(skill_ohne_dateien, tmp_path, monkeypatch):
    read_text = Path.read_text

    def read_strict(self, *args, **kwargs):
        if self.name == 'originale.json':
            assert kwargs.get('encoding') == 'utf-8'
        return read_text(self, *args, **kwargs)

    monkeypatch.setattr(Path, 'read_text', read_strict)
    assert TOOL.original(2025, 'Deutsch', tmp_path / 'out')['status'] == 'source_only'


@pytest.mark.parametrize('entry', ENTRIES, ids=[f"{e['year']}-{e['subject']}" for e in ENTRIES])
def test_alle_sechs_originale_bytegleich(entry, skill_ohne_dateien, tmp_path, monkeypatch):
    local = os.environ.get('KOMPASS_ORIGINALS_DIR')
    if not local:
        pytest.skip('Lizenzierte Originale nicht Teil des öffentlichen Tests.')
    original = Path(local) / Path(entry['file']).name
    shutil.copyfile(original, skill_ohne_dateien / entry['file'])
    write_text = Path.write_text

    def write_strict(self, *args, **kwargs):
        if self.name.endswith('_Quellen_und_Lizenz.txt'):
            assert kwargs.get('encoding') == 'utf-8'
        return write_text(self, *args, **kwargs)

    monkeypatch.setattr(Path, 'write_text', write_strict)
    result = TOOL.original(entry['year'], entry['subject'], tmp_path / 'out')
    assert result['unchanged'] is True
    assert Path(result['file']).read_bytes() == original.read_bytes()
    note = Path(result['attribution_file']).read_text(encoding='utf-8')
    assert '© IBBW' in note and entry['license_url'] in note and entry['sha256'] in note
