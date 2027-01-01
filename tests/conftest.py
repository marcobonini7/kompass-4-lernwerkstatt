import json
from pathlib import Path

import pytest

SKILL = Path(__file__).resolve().parents[1] / 'skills/kompass-4-lernwerkstatt'


@pytest.fixture
def deutsch():
    v = json.loads((SKILL / 'references/volltest-vorlagen.json').read_text(encoding='utf-8'))['Deutsch']
    tasks = [
        dict(t, id=i, prompt='Übung', solution='Lösung',
             rubric=[{'criterion': 'richtig', 'points': t['points']}])
        for i, t in enumerate(v['tasks'], 1)
    ]
    return dict(subject='Deutsch', reference_year=2025, duration_minutes=45,
                reading_minutes=v['reading_minutes'], review_minutes=v['review_minutes'],
                reading_lines=['Eine Übungszeile.'], tasks=tasks)
