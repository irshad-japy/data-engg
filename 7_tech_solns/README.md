# Seven technologies · SQL101–SQL175

[Browse the 75 lessons](INDEX.md) · [Test report](VALIDATION.md) · [Project prompt](../IMPROVED_PROMPT.md)

Start with [third-highest salary](SQL131/README.md). Compare it to [employees at a tied salary level](SQL157/README.md). Then try [ROWS vs RANGE](SQL172/README.md), [sessions](SQL174/README.md) and [consecutive dates](SQL175/README.md).

## Practice from the repository root

Open the extracted data-engg directory on the native Ubuntu filesystem. Use Java 17 for Spark. The repository already contains pyproject.toml.

```bash
uv python install 3.12
uv sync
bash 07_RUN_7_TECH.sh 131 sql
bash 07_RUN_7_TECH.sh 131 pandas
bash 07_RUN_7_TECH.sh 131 pyspark
bash 07_RUN_7_TECH.sh 131 spark_sql
bash 07_RUN_7_TECH.sh 131 all
bash 07_RUN_7_TECH.sh all all
```

The last command reuses one local Spark session. All commands above stay local. The original azure_practice/04_RUN_SQL.sh still runs the original SQL track. Other IDs in the original master index belong to separate tracks.

## Teach the lesson

1. Open the lesson README and show the input. Ask viewers to predict a row before revealing the result.
2. Show sql.sql and run the SQL command. Each alternative has its own file and test. Compare the result with the worked example.
3. Show the same operation in Pandas, then PySpark and Spark SQL. Discuss any sorting, grouping and tie rules.
4. For cloud practice follow CLOUD.md. Databricks hosts the SQL. ADF orchestrates the notebook. The 19 lessons marked Visual also have manual Mapping Data Flow recipes. Glue uses the PySpark transformation with S3 files. These examples require your own service configuration.
5. Share only the matching file from youtube_zips, such as SQL131.zip. Upload it to your chosen hosting service and put its public link in the video description. The index uses relative local links. No files have been published.

## Rebuild audience ZIPs after edits

Review the lesson contents before publishing. Keep the Databricks query and Glue solve function synchronized with any changes to spark.sql and pyspark_solution.py. Maintain the same values in the CSV and setup.sql. The packaging command replaces the generated ZIPs and checksum list.

```bash
uv run 7_tech_solns/package_lessons.py
(cd 7_tech_solns/youtube_zips && sha256sum -c SHA256SUMS)
```

For a completely new project only, initialize with `uv init --python 3.12`, add packages with `uv add pandas==2.3.3 pyspark==3.5.3`, then use `uv sync` and `uv run run.py all` after copying a lesson. Each audience ZIP already has its own project metadata.
