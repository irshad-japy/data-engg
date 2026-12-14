# Python Interview Practice — 75 hands-on problems

No Azure services, Spark, Docker or paid resources are required. Every exercise uses standard-library Python and self-contained sample input. Start with [PYTHON_INDEX.md](PYTHON_INDEX.md), select an exercise, read its fictional past-tense story, predict the output, run it and compare the displayed stages.

## Setup in WSL2 / VS Code
1. Extract the parent ZIP under `~/projects/` on the Linux filesystem.
2. Open Ubuntu WSL, enter `~/projects/ird-projects/data-engg/python_practice` (adjust the path to your extraction location), then run `code .`.
3. In VS Code select **Terminal > New Terminal** and check `uv --version`.
4. Run `bash 01_SETUP.sh`. It installs Python 3.12 if needed and uses `uv sync` to create the shared `data-engg/.venv`. The parent project already has `pyproject.toml`; do not initialize it again. For a new standalone project, use `uv init --python 3.12`, `uv sync`, and `uv run <command>`; add optional libraries with `uv add <pkg>` only when required.
5. Open the index, click a guide, and press Ctrl+Shift+V for Markdown Preview. Run the matching command in the terminal.

```bash
bash 01_SETUP.sh
bash 02_RUN_PYTHON.sh 1
bash 02_RUN_PYTHON.sh 69
bash 02_RUN_PYTHON.sh all
```

Select a method: `bash 02_RUN_PYTHON.sh 4 --method 2`. Use `--method all` or omit the flag for every method of an exercise.

Direct execution: `uv run solutions/py069.py`. Every script prints input, intermediate values where applicable, final output and checks an independently specified expected result with an assertion. Loop stages show completed loop state; individual iterations are not all traced. One-expression exercises may have only one transformation. Sets are unordered; intermediate set displays can vary while final sorted output stays reproducible. Edge-case notes identify additional tests to try; they are not automatically verified unless represented by the sample input.

## Suggested study schedule (five problems/day)
- Days 1–2: PY001–PY010 — strings
- Days 3–4: PY011–PY020 — numbers and loops
- Days 5–6: PY021–PY030 — algorithms and searching
- Days 7–8: PY031–PY040 — functions, recursion, generators, exceptions
- Days 9–10: PY041–PY050 — OOP, files, ETL
- Days 11–12: PY051–PY060 — lists, tuples, sets
- Days 13–14: PY061–PY070 — dictionaries and functional tools
- Day 15: PY071–PY075 — collections and nested records

## Validation
See `reports/VALIDATION.md` and `reports/python_validation.log`. Local tests were executed with Python 3.13.5 because 3.12 was unavailable here; the target environment is 3.12 and the code uses compatible language features. The exercises themselves need no additional packages; root setup also installs the existing Spark dependencies. These are teaching examples, not production-ready libraries.
