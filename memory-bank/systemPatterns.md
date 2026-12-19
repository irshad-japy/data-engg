# System Patterns

## Python practice architecture

- `python_practice/guides/PYnnn.md`: problem statement, examples, methods, run commands, and edge cases.
- `python_practice/solutions/pynnn.py`: runnable implementation with selectable methods.
- `python_practice/PYTHON_INDEX.md`: catalog and links.
- `python_practice/tests/run_practice.py`: isolated-process validation runner.
- `python_practice/02_RUN_PYTHON.sh`: `uv run` wrapper around the validation runner.

## Implementation patterns

- Solutions use only the standard library unless a problem explicitly requires otherwise.
- Each selected method prints a line beginning with `Final:` and asserts the expected sample result.
- Exercise ranges must be updated consistently in the index, README, and validation runner.

