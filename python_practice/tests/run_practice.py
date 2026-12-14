"""Execute every selected standalone solution in an isolated process."""
import argparse
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('problem', nargs='?', default='all', help='all, 1–75, or PY001–PY075')
parser.add_argument("--method", choices=["all", "1", "2", "3", "4", "5", "6"], help="Select a solution method for one exercise")
args = parser.parse_args()
if args.problem.lower() == 'all':
    ids = range(1, 76)
else:
    try:
        number = int(args.problem.lower().removeprefix('py'))
        if not 1 <= number <= 75:
            raise ValueError
    except ValueError:
        parser.error('Choose all or an exercise number between 1 and 75.')
    ids = [number]
if args.method is not None and len(ids) != 1:
    parser.error("--method requires a single exercise")
passed = 0
for number in ids:
    path = ROOT / 'solutions' / f'py{number:03}.py'
    process = subprocess.run([sys.executable, str(path)] + (["--method", args.method] if args.method not in (None, "all") else []), capture_output=True, text=True, timeout=15)
    print(f'\n--- PY{number:03} ---')
    print(process.stdout, end='')
    if process.returncode == 0 and 'Final:' in process.stdout:
        print(f'PY{number:03}: PASS')
        passed += 1
    else:
        print(process.stderr, end='')
        print(f'PY{number:03}: FAIL')
print(f'\n{passed}/{len(ids)} Python exercises passed')
sys.exit(0 if passed == len(ids) else 1)
