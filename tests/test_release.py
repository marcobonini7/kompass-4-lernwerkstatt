import os
import subprocess
import sys
from pathlib import Path
from zipfile import ZipFile

import pytest

BUILDER = Path(__file__).resolve().parents[1] / 'tools/build_release.py'


@pytest.fixture
def repo(tmp_path):
    def git(*args, **kwargs):
        return subprocess.check_output(['git', *args], cwd=tmp_path, **kwargs)

    git('init', '-q')
    git('config', 'user.name', 'Test')
    git('config', 'user.email', 'test@example.invalid')
    (tmp_path / 'release').mkdir()
    return tmp_path, git


def build(path, output='skill.zip'):
    return subprocess.run([sys.executable, str(BUILDER), 'skill', 'HEAD', output], cwd=path,
                          env={**os.environ, 'PYTHONIOENCODING': 'utf-8'},
                          capture_output=True, text=True, encoding='utf-8', check=False)


def test_zip_stabil_und_ohne_nicht_gelistete_datei(repo):
    path, git = repo
    (path / 'README.md').write_bytes(b'aus dem Commit\n')
    (path / 'release/skill-files.txt').write_bytes(b'README.md\n')
    (path / 'nicht-im-zip.pdf').write_bytes(b'test')
    git('add', 'README.md', 'release/skill-files.txt', 'nicht-im-zip.pdf')
    git('commit', '-qm', 'Test')
    (path / 'README.md').write_bytes(b'aus dem Arbeitsordner\n')
    for name in ('eins.zip', 'zwei.zip'):
        result = build(path, name)
        assert result.returncode == 0, result.stderr
        with ZipFile(path / name) as archive:
            assert archive.namelist() == ['README.md']
            assert archive.read('README.md') == b'aus dem Commit\n'
    assert (path / 'eins.zip').read_bytes() == (path / 'zwei.zip').read_bytes()


@pytest.mark.parametrize('bad', ['../ausserhalb.txt', 'C:/absolut.txt', 'extern.pdf', '.local/geheim.txt',
                                 'assets/privat/.env', 'skills/kompass-4-lernwerkstatt/assets/geheim.txt'])
def test_unsicherer_listeneintrag(repo, bad):
    path, git = repo
    if bad.startswith(('assets/', 'skills/')):
        candidate = path / bad
        candidate.parent.mkdir(parents=True)
        candidate.write_text('nicht freigegeben\n', encoding='utf-8')
        git('add', '--', bad)
    (path / 'release/skill-files.txt').write_text(bad + '\n', encoding='utf-8')
    git('add', 'release/skill-files.txt')
    git('commit', '-qm', 'Test')
    result = build(path)
    assert result.returncode != 0 and 'Unzulässiger Paketpfad' in result.stderr
    assert not (path / 'skill.zip').exists()


def test_symlink_im_git_baum(repo):
    path, git = repo
    (path / 'release/skill-files.txt').write_text('README.md\n', encoding='utf-8')
    oid = git('hash-object', '-w', '--stdin', input=b'secret.txt').decode().strip()
    git('update-index', '--add', '--cacheinfo', f'120000,{oid},README.md')
    git('add', 'release/skill-files.txt')
    git('commit', '-qm', 'Test')
    result = build(path)
    assert result.returncode != 0 and 'Keine reguläre Datei' in result.stderr
    assert not (path / 'skill.zip').exists()


def test_git_ersatzrefs_aendern_den_quellinhalt_nicht(repo):
    path, git = repo
    (path / 'release/skill-files.txt').write_bytes(b'README.md\n')
    (path / 'README.md').write_bytes(b'Original\n')
    git('add', 'README.md', 'release/skill-files.txt')
    git('commit', '-qm', 'Original')
    original = git('rev-parse', 'HEAD').decode().strip()
    (path / 'README.md').write_bytes(b'Andere Fassung\n')
    git('add', 'README.md')
    git('commit', '-qm', 'Andere Fassung')
    replacement = git('rev-parse', 'HEAD').decode().strip()
    git('update-ref', f'refs/replace/{original}', replacement)
    result = subprocess.run([sys.executable, str(BUILDER), 'skill', original, 'skill.zip'], cwd=path,
                            capture_output=True, text=True, encoding='utf-8', check=False)
    assert result.returncode == 0, result.stderr
    with ZipFile(path / 'skill.zip') as archive:
        assert archive.read('README.md') == b'Original\n'
