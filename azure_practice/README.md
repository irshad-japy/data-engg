# 250 Azure Data Engineering Practice Problems

Start locally: on WSL2 install Java 17 (`sudo apt update && sudo apt install -y openjdk-17-jdk`) and ensure uv is installed. Extract under ~/projects (not /mnt/c). Run the commands below from `azure_practice/`. The uv project is now in the parent `data-engg/` directory; do not initialize again. To recreate from scratch use `uv init --python 3.12`, `uv add pyspark==3.5.3 delta-spark==3.2.1`, `uv sync` and `uv run ...`.

```bash
bash 01_SETUP.sh
bash 02_RUN_PYSPARK.sh 2
bash 02_RUN_PYSPARK.sh all
bash 03_RUN_ADF_SIM.sh
```

The local script shows input, intermediate and final rows and physical plan. Logs are saved under reports. Expected outcomes are manually derived; these are not golden-output automated tests. For ADF the local simulation demonstrates core concepts only, not a full service emulator. Labs 46–75 use actual Azure Databricks notebooks (no automatic deployment); 76–100 are manual ADF recipes and SQL, not importable pipeline ARM JSON. Some Delta APIs could run locally but notebooks here require Databricks features and widgets. Read `guides/AZURE_SETUP.md` before provisioning resources. Only use a dedicated practice schema and resource group. Cleanup instructions are in that guide.

## Study route
Read `INDEX.md`, open numbered guide, inspect fixtures, run the exercise, compare expected observations, and explain the code aloud. Start with 2, 5, 10, 28, 32, 35, 47, 51, 61, 66, 80, 87, 99. Do not run every Azure lab simultaneously. Use the same baseline resources sequentially; stop compute and remove resources when finished.

## Validation status
See reports/VALIDATION.md. No Azure deployment was performed. No screenshots of actual portal sessions are included. The guides provide textual click paths. ADF recipes require manual field configuration. The project is a training scaffold, not a production-ready deployment.

## Optional local Delta lab
`uv run solutions/delta_local.py` practices create, merge, history and time travel (46,47,52,54). Maven artifact download is needed on first run. Expected latest rows 4 and previous rows 3. Not executed here.

## New SQL practice (101–175)
Run `bash 04_RUN_SQL.sh 101` or `bash 04_RUN_SQL.sh all`. Uses standard-library SQLite, no additional SQL server required. See `guides/SQL_SETUP.md` for cloud adaptations. All original guides now include fictional past-tense stories.

## Study plan
Study five problems per day: days 1–9 PySpark, days 10–15 Databricks, days 16–20 ADF, days 21–30 SQL, days 31–35 window functions.

## New standalone Python practice (75 problems)
Start with [python_practice/PYTHON_INDEX.md](../python_practice/PYTHON_INDEX.md) and [setup guide](../python_practice/README.md). The module uses only the Python standard library and the shared root uv project; Spark is not required.

```bash
cd ../python_practice
bash 01_SETUP.sh
bash 02_RUN_PYTHON.sh all
```

Extend the study schedule with days 36–45 for general Python and days 46–50 for collections, comprehensions and functional tools. Alternatively, practice Python first if you are new to programming. See `../python_practice/reports/VALIDATION.md` for execution limitations.
