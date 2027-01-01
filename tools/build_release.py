import argparse
import subprocess
from pathlib import Path
from zipfile import ZIP_STORED, ZipFile, ZipInfo


SKILL_ROOT = 'skills/kompass-4-lernwerkstatt/'
# Unabhängige Obergrenze: Die Liste aus dem Commit ist keine Freigabe beliebiger Pfade.
SKILL_FILES = frozenset(SKILL_ROOT + path for path in (
    'SKILL.md', 'agents/openai.yaml', 'assets/icon.svg', 'assets/originale.json',
    'assets/originals/LIZENZNACHWEISE.json', 'assets/originals/QUELLEN_UND_LIZENZEN.md',
    'references/bewertung.md', 'references/deutsch.md', 'references/einstieg.md',
    'references/lizenz.md', 'references/mathematik.md', 'references/originaltests.md',
    'references/quellen.md', 'references/vergleich-2025-2026.md',
    'references/volltest-vorlagen.json', 'references/volltests.md', 'scripts/testwerkzeug.py',
))
PUBLIC_FILES = {
    'skill': SKILL_FILES | {'LICENSE.md', 'README.md', 'requirements.txt',
                            'examples/deutsch.json', 'examples/deutsch-punkte.json',
                            'examples/mathematik.json', 'examples/mathematik-punkte.json'},
    'chatgpt': SKILL_FILES | {'LICENSE.md', 'plugin.json', '.codex-plugin/plugin.json'},
}


def git(*args):
    return subprocess.check_output(['git', '--no-replace-objects', *args])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('kind', choices=('skill', 'chatgpt'))
    parser.add_argument('ref')
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    commit = git('rev-parse', '--verify', '--end-of-options', args.ref + '^{commit}').decode('ascii').strip()
    manifest = git('show', f'{commit}:release/{args.kind}-files.txt').decode('utf-8')
    names = [line.strip() for line in manifest.splitlines() if line.strip()]
    if not names or names != sorted(set(names)):
        parser.error('Die Dateiliste muss nichtleer, eindeutig und sortiert sein.')
    data = {}
    for name in names:
        if name not in PUBLIC_FILES[args.kind]:
            parser.error(f'Unzulässiger Paketpfad: {name}')
        mode = git('ls-tree', '-z', commit, '--', ':(literal)' + name).partition(b' ')[0]
        if mode not in (b'100644', b'100755'):
            parser.error(f'Keine reguläre Datei im Commit: {name}')
        data[name] = git('show', f'{commit}:{name}')
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(args.output, 'x', compression=ZIP_STORED) as archive:
        for name, body in data.items():
            info = ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, body)
    print(f'{args.kind}: {len(names)} Dateien aus {commit}')


if __name__ == '__main__':
    main()
