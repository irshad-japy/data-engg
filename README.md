# data-engg

[Start here — seven technologies, 75 SQL lessons and individual YouTube ZIPs](7_tech_solns/README.md) · [Lesson index](7_tech_solns/INDEX.md)

One shared uv project for Azure and Python practice on WSL2 (Python 3.12).

## Setup from the repository root

```bash
cd ~/projects/ird-projects/data-engg
uv --version
bash 01_SETUP.sh
```

The setup script installs Python 3.12 and runs `uv sync`, creating root `.venv/` and `uv.lock`. Do not initialize an existing project again. For a new project only, use `uv init --python 3.12`, `uv add pyspark==3.5.3 delta-spark==3.2.1 pandas==2.3.3`, `uv sync`, and `uv run <command>`.

For Spark exercises, install Java 17 separately: `sudo apt update && sudo apt install -y openjdk-17-jdk`.

## Run from repository root

```bash
bash python_practice/02_RUN_PYTHON.sh 1
bash python_practice/02_RUN_PYTHON.sh 1 --method 2
bash python_practice/02_RUN_PYTHON.sh all
bash azure_practice/02_RUN_PYSPARK.sh 2
bash azure_practice/03_RUN_ADF_SIM.sh
bash azure_practice/04_RUN_SQL.sh all
uv run python -c 'import sys; print(sys.executable)'
```

Both subfolder setup scripts delegate to the same root setup. Existing practice guides retain their subfolder-relative commands: enter the corresponding directory first. No nested uv projects are needed. If an older copy has nested `.venv`, `uv.lock`, or `pyproject.toml` files, do not overlay the ZIP blindly; extract into a fresh directory or back up and migrate the old copy first.

- [Python practice index](python_practice/PYTHON_INDEX.md)
- [Azure practice index](azure_practice/INDEX.md)
- [Restructure validation](RESTRUCTURE_REPORT.md)

Legacy pandas and mstar examples are retained unchanged; their extra dependencies are not included in the original Azure/Python practice configuration. Install their required packages separately into the root project with `uv add` if needed.
