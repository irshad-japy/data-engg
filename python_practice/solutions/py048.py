import tempfile
from pathlib import Path

data = "first\nsecond\n"
print("Input:", repr(data))
with tempfile.TemporaryDirectory() as folder:
    path = Path(folder)/'sample.txt'
    path.write_text(data,encoding='utf-8')
    with path.open(encoding='utf-8') as f: result = [line.strip() for line in f]
print("Stage 1:", 'folder', repr(folder), 'result', repr(result))

EXPECTED = ['first', 'second']
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))
