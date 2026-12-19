# Active Context

## Current focus

`PY076` is complete with three user-supplied approaches: nested loops followed by `join()`, a list comprehension returning a list, and a generator expression with `join()` returning a string.

## Architecture summary

The practice collection pairs numbered Markdown guides with standalone solution scripts and registers them in a central index and isolated-process runner.

## Next three tasks

1. Review or add the next requested practice problem.
2. Keep exercise counts and ranges synchronized when adding another problem.
3. Re-run the full isolated-process suite after future solution changes.

## Active considerations

- The primary function should clearly distinguish reversing characters within words from reversing the order of words.
- All methods use `split()` and therefore normalize whitespace.
- Methods 1 and 3 return the final space-separated string; method 2 returns a list.
- Method 1 intentionally demonstrates `res = s + res`, matching the supplied sample.

## Recent changes

- Added `guides/PY076.md` and `solutions/py076.py`.
- Extended the index, README, and validation runner through PY076.
- Confirmed 76/76 exercises pass with Python 3.12.3 in the shared `uv` environment.
- Replaced the earlier PY076 implementations with the supplied nested-loop, list-comprehension, and joined-generator samples.
- Updated the PY076 input to `"Python is fun"`; method 2 expects `["nohtyP", "si", "nuf"]`, while methods 1 and 3 expect `"nohtyP si nuf"`.
- Updated the guide's complete examples to explicitly define and invoke `method_1()`, `method_2()`, and `method_3()` in sync with the solution file.
- Updated method 1 to retain the helper list as an intermediate stage, join it, and assert the final string.
