# Restructure validation

- Single root pyproject.toml and .python-version (3.12); preserved original Spark dependency pins. Removed redundant nested Python configuration.
- Restored PY002–PY075 from solutions_bkp into solutions; compared the complete folders byte-for-byte using diff -qr, then removed the identical backup folder. PY001 six-method implementation retained.
- Updated runner to forward --method for PY001; all six selections passed.
- 75/75 Python exercises passed; 75/75 SQL exercises passed snapshot comparison; ADF local simulation passed. These checks used uv with the available system Python 3.13.5 in offline, no-project validation mode, not the target shared environment.
- All seven shell scripts passed bash -n. Git metadata retained; generated Python, notebook and SonarLint caches removed. Original historical reports retained.
- Python 3.12 download failed due to DNS/network restrictions. Root uv sync, lock generation, shared environment execution and Spark runtime were not validated here. No .venv or fabricated lockfile is shipped; root setup generates both locally. No Azure deployment attempted.
- Legacy pandas/mstar sources were not changed or tested; their dependency requirements were not added to the original project pins.
