# Active Context

## Current focus

SQL index cleanup and browser presentation improvements are complete for `7_tech_solns/SQL101` through `SQL175`.

## Architecture summary

The practice collection pairs numbered Markdown guides with standalone solution scripts and registers them in a central index and isolated-process runner.

## Next three tasks

1. Handle the next requested repository maintenance or practice problem.
2. Keep exercise counts and ranges synchronized when adding another problem.
3. Re-run the relevant validation suite after future source changes.

## Active considerations

- The primary function should clearly distinguish reversing characters within words from reversing the order of words.
- All methods use `split()` and therefore normalize whitespace.
- Methods 1 and 3 return the final space-separated string; method 2 returns a list.
- Method 1 intentionally demonstrates `res = s + res`, matching the supplied sample.

## Recent changes

- Center-aligned all four columns in `7_tech_solns/INDEX.md` using standard Markdown table alignment so lesson links, problem names, method counts, and ADF values render consistently in browser viewers.
- Removed the `Audience download` column and all 75 ZIP links from `7_tech_solns/INDEX.md` while preserving all lesson rows and the four remaining columns.
- Deleted `title.txt`, `description.txt`, `hashtags.txt`, and `thumbnail.jpg` from every directory in the inclusive range `7_tech_solns/SQL101` through `SQL175` (300 files total).
- Verified that all 75 requested SQL directories remain and none of the four filenames remain in the requested range.
- Deleted `execution-flow.png` and `flow.mmd` from every directory in the inclusive range `7_tech_solns/SQL114` through `SQL175` (124 files total).
- Verified that none of those two filenames remain in the requested directory range.
- Added `guides/PY076.md` and `solutions/py076.py`.
- Extended the index, README, and validation runner through PY076.
- Confirmed 76/76 exercises pass with Python 3.12.3 in the shared `uv` environment.
- Replaced the earlier PY076 implementations with the supplied nested-loop, list-comprehension, and joined-generator samples.
- Updated the PY076 input to `"Python is fun"`; method 2 expects `["nohtyP", "si", "nuf"]`, while methods 1 and 3 expect `"nohtyP si nuf"`.
- Updated the guide's complete examples to explicitly define and invoke `method_1()`, `method_2()`, and `method_3()` in sync with the solution file.
- Updated method 1 to retain the helper list as an intermediate stage, join it, and assert the final string.
