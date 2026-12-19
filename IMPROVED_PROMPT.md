# Reusable project prompt

Inspect the attached data-engg project and list its actual SQL exercises before making changes. Preserve the original IDs, data, expected results and existing practice tracks. Build a self-contained learning pack for each SQL exercise in 7_tech_solns/SQLnnn. Keep the repository on WSL2, Python 3.12 and one root uv project.

Teach each problem with SQLite, Pandas, PySpark DataFrames and Spark SQL. Use the same input and expected rows. Add common SQL alternatives where they teach different techniques. Explain ordering, ties, duplicate keys, missing values and boundary conditions wherever relevant. Avoid adding variants that only change formatting.

Show Azure Databricks with an importable source notebook, Azure Data Factory with a notebook pipeline and selected visual Mapping Data Flow instructions, and AWS Glue with a Spark job that reads typed CSV from S3 and writes to a new Parquet destination. Explain what runs on each service. Include setup, verification and cleanup without embedding account details or credentials.

For each problem include a beginner story, sample tables, a Mermaid execution diagram, a worked example, plain-English comments and a guide to the chained operations. Cover the intermediate calculations in medium and advanced lessons. Add a single-problem runner and a suite runner. Compare columns and values against the supplied snapshots. Record the exact scope of local and live cloud verification separately.

Package each lesson with its own inputs, solutions, guides and standalone uv metadata in 7_tech_solns/youtube_zips. Generate a linked index and checksums. Reopen each archive and verify that no parent repository files are required. Return the complete refactored project ZIP excluding environments, caches, secrets and private repository history.
