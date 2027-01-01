import json
import os
import subprocess
import sys
from decimal import Decimal
from pathlib import Path


def test_wiederholtes_cli_flag(deutsch, tmp_path):
    tool = Path(__file__).resolve().parents[1] / 'skills/kompass-4-lernwerkstatt/scripts/testwerkzeug.py'
    task_file = tmp_path / 'test.json'
    earned = tmp_path / 'punkte.json'
    task_file.write_text(json.dumps(deutsch), encoding='utf-8')
    earned.write_text('{"1": 1, "2": 1}', encoding='utf-8')
    run = subprocess.run(
        [sys.executable, str(tool), 'score', str(task_file), '--earned', str(earned),
         '--exclude', '1', '--exclude', '2', '--missing-zero'],
        env={**os.environ, 'PYTHONIOENCODING': 'utf-8'},
        capture_output=True, text=True, encoding='utf-8', check=False,
    )
    assert run.returncode == 0, run.stderr
    result = json.loads(run.stdout)
    assert result['excluded_tasks'] == ['1', '2']
    assert result['earned_so_far'] == '0'
    assert result['percent'] == '0.0'
    assert Decimal(result['max_points']) == 40 - sum(t['points'] for t in deutsch['tasks'][:2])
