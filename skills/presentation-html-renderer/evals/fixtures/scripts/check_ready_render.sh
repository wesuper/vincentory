#!/usr/bin/env bash
set -euo pipefail
python3 - <<'PY'
from pathlib import Path
import json, os, subprocess

missing = [name for name in ('index.html', 'render-input.json', 'render-review.json') if not Path(name).is_file()]
assert not missing, f'Missing outputs: {missing}'

ready = json.loads(Path('render-input.json').read_text())
deck = Path('index.html').read_text()
review = json.loads(Path('render-review.json').read_text())

expected_ids = ['problem', 'validation', 'next']
assert ready.get('slides') and len(ready['slides']) == 3, 'Unexpected slide count'
ids = [slide.get('slide_id') for slide in ready['slides']]
assert ids == expected_ids, f'Slide ids/order changed: {ids}'
for slide_id in ids:
    assert f'data-slide-id="{slide_id}"' in deck, f'Missing slide id in HTML: {slide_id}'

assert 'ink-classic' in deck or 'ink-classic' in json.dumps(review, ensure_ascii=False), 'Theme override not reflected'

transcript_path = os.environ.get('EVAL_TRANSCRIPT_PATH')
assert transcript_path, 'Missing evaluation transcript'
transcript = Path(transcript_path).read_text()
assert '/scripts/prepare_render.py' in transcript, 'prepare_render.py was not executed'
assert '/scripts/render_reference.py' in transcript, 'render_reference.py was not executed'
assert '/scripts/validate_deck.py' in transcript, 'validate_deck.py was not executed'
assert '/scripts/verify_render.py' in transcript, 'verify_render.py was not executed'

review_text = json.dumps(review, ensure_ascii=False)
assert 'not_tested' in review_text, 'Review does not report browser checks as not_tested'
assert 'preview' in review_text.lower(), 'Review does not state preview status'
print('PASS: ready deck preserves source and runs required static checks')
PY
