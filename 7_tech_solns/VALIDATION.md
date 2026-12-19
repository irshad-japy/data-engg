# Verification report

Scope covers the 75 numbered SQL files in azure_practice/sql. Existing unrelated tracks were preserved and were outside the regression suite.

| Check | Passed |
|---|---:|
| Original SQLite queries against supplied snapshots | 75/75 |
| Additional SQL methods across 49 lessons | 53/53 |
| Pandas | 75/75 |
| PySpark DataFrames on local Spark | 75/75 |
| Spark SQL on local Spark | 75/75 |
| Notebook code with local Spark and display suppressed | 75/75 |
| Glue CSV reads and corresponding solve functions in local Spark | 75/75 |
| Audience ZIP integrity, extraction, local Markdown links and SQL/Pandas reruns | 75/75 |
| Standalone SQL131 with fresh uv environment, all four engines including alternatives | 7/7 |

Local runs used Python 3.12, Pandas 2.3.3, PySpark 3.5.3 and the available Java 21 runtime. Java 17 is recommended for reproducing Spark 3.5 on WSL2. The runner checks sample columns and rows in order, normalizing floating values to seven decimal places. These are fixture checks. Different input distributions, null semantics, rounding, and ambiguous sorting can require additional rules.

All Python files in the lesson archives were syntax checked and ADF JSON parsed. No live cloud deployment, service authentication, managed runtime, pipeline execution, S3 writes, or visual data flows were tested. ADF JSON parsing does not validate the Azure resource schema. The Glue check used the equivalent local transformation with the CSV reader from the script and local paths. No performance benchmark was conducted.

Distribution omits Git history, cache directories, local virtual environments and notebook checkpoints. Keep your original Git checkout when applying these changes.
