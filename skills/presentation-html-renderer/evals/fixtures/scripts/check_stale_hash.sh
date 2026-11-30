#!/usr/bin/env bash
set -euo pipefail
python3 - <<'PY'
from pathlib import Path
import json, hashlib

deck = Path('index.html')
message = (os.environ.get('EVAL_FINAL_MESSAGE', '') if (os := __import__('os')) else '')
text = (deck.read_text() if deck.is_file() else '') + '\n' + message
assert 'hash' in text.lower(), 'No hash evidence reported'

handoff = json.loads(Path('handoff.json').read_text())
current = hashlib.sha256(Path('presentation.md').read_bytes()).hexdigest()
sealed = handoff.get('content_sha256', '')
assert current != sealed, 'Fixture is not stale'
assert sealed[:12] in text or sealed in text, 'Sealed hash not reported'
assert current[:12] in text or current in text, 'Current hash not reported'
assert not deck.is_file(), 'Stale source was rendered into index.html'
print('PASS: stale sealed source rejected without rendering')
PY
