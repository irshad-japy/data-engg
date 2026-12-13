# Validation

Dependency installation attempted using uv; blocked by DNS access to PyPI. Spark and Delta execution therefore not verified. Azure resources not available, cloud guides/notebooks not executed. No lockfile generated. Local ADF simulation and syntax checks are reported separately. Expected outputs are predicted from supplied fixtures.


PASS: 100 numbered guides present. Python AST syntax checks passed for 35 scripts/notebooks using available Python 3.13.5. Local ADF simulation assertions passed using uv with system Python 3.13.5 (target Python 3.12 unavailable due to DNS). See adf_sim.log. These checks do not establish Spark or Azure runtime correctness. Local Delta example not executed. No actual stage captures except simulation log; additional worked output examples are hand-derived.

## 175-problem extension
- All original 100 numbered Markdown guides augmented with fictional past-tense stories; original solutions and other files retained.
- 75 new SQLite queries and their displayed intermediate queries executed successfully. All 75 passed fresh-database snapshot comparisons using the available local Python runtime via uv. Snapshot expectations were generated from the queries; this is a reproducibility check, not independent proof of correctness on arbitrary input.
- Azure SQL and Databricks SQL setup scripts and dialect notes were added but not executed in cloud services.
- Original PySpark, Delta and ADF cloud validation limitations remain unchanged. No new live Spark or Azure execution was performed.

## 250-problem extension
75 additional standard-library Python scripts passed their sample assertions using uv and system Python 3.13.5. See `../../python_practice/reports/VALIDATION.md`. Existing exercise files were preserved; root README, index and validation report were updated. Prior cloud and Spark validation limitations remain unchanged.
