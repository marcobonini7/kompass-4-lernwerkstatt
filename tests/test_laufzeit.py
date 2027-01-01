import json
import os
import subprocess
import sys
from pathlib import Path


def test_ohne_reportlab_keine_scheindateien(deutsch, tmp_path):
    tool = Path(__file__).resolve().parents[1] / 'skills/kompass-4-lernwerkstatt/scripts/testwerkzeug.py'
    data = tmp_path / 'test.json'
    out = tmp_path / 'out'
    data.write_text(json.dumps(deutsch), encoding='utf-8')
    result = subprocess.run([sys.executable, '-S', str(tool), 'render', str(data), '--outdir', str(out)],
                            env={**os.environ, 'PYTHONIOENCODING': 'utf-8'}, capture_output=True,
                            text=True, encoding='utf-8', check=False)
    assert result.returncode == 2
    assert 'ReportLab fehlt' in result.stderr
    assert 'Textfassung' in result.stderr and 'Traceback' not in result.stderr
    assert not result.stdout and not out.exists()
