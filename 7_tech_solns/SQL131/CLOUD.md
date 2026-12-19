# SQL131 · Third highest distinct salary

Count distinct pay levels. Skip the first two and take one value. Both 80s consume just one position.

All cloud runs are optional and may incur charges. Use a dedicated sandbox. These examples contain no account credentials.

## Azure Databricks

1. In Workspace, open a practice folder and import [databricks.py](databricks.py) as a source notebook. Name it SQL131. Attach compatible Spark compute (Spark 3.5 or later).
2. Run the first cell. It loads employees as temporary views in this session. Existing temporary views with these names will be replaced.
3. Run the query cell. It executes the Spark SQL version and displays salary.
4. Run the last cell to compare the sample rows with the original answer. A mismatch fails the notebook. Copy the workspace notebook path for ADF.

## Azure Data Factory

[adf_pipeline.json](adf_pipeline.json) orchestrates the notebook above. The transformation runs on Databricks.

1. In ADF Studio choose Manage → Linked services → New → Azure Databricks. Configure a service named LS_Databricks using approved authentication and compute. Test the connection. Its identity needs permission to run the notebook and use the compute.
2. Select Author → New pipeline. Open the code editor and use the supplied pipeline JSON. If entering it visually, name the pipeline PL_SQL131, add a String parameter notebookPath and add a Databricks Notebook activity.
3. Set the linked service to LS_Databricks. Set Notebook path using dynamic content `@pipeline().parameters.notebookPath`. Supply your copied absolute workspace path as the parameter. The default assumes /Shared/SQL131.
4. Validate and Debug. Inspect the activity output and linked notebook run for the sample check. This pipeline displays and validates the data without creating a permanent sink.

### Optional visual Mapping Data Flow

1. Upload the included CSV files to a practice storage folder. In ADF Studio choose Author → Data flows → New mapping data flow. Add one delimited-text source per file, enable headers and set numeric fields to integer. Treat empty cells as null.
2. Filter with `!isNull(salary)`. Rank by salary descending, enable Dense and call the rank pos. Filter with `pos == 3`. Aggregate by salary with a temporary row count to collapse ties.
3. Add Select and keep only salary. Use Data Preview to check the rows below. For a saved result, add a Sink pointing to a fresh folder and run a Data Flow activity.
4. Turn off Data Flow Debug after practice. Distributed files can have a different physical row order.

## AWS Glue

1. Copy employees.csv directly into `s3://YOUR-BUCKET/practice/SQL131/input/`. Preserve the filenames and header row.
2. Create a Spark ETL job in AWS Glue Studio with a Spark 3.5 compatible runtime (for example Glue 5.0). Paste [aws_glue.py](aws_glue.py) in the script editor. Use a role with access to the job script, input, output and logs. Set a short timeout and zero retries for practice.
3. Under job parameters supply `--INPUT_PATH` = `s3://YOUR-BUCKET/practice/SQL131/input/` and `--OUTPUT_PATH` = `s3://YOUR-BUCKET/practice/SQL131/results/run01/`. Glue provides JOB_NAME. Replace YOUR-BUCKET.
4. Save and run once. The job reads typed CSVs, calls solve, prints sample rows to logs and writes Parquet part files. Compare values with [expected.json](expected.json). Use a new run folder on repeats. An existing destination intentionally fails.
5. After practice stop active compute and debug sessions. Remove only your test job, test pipeline, notebook, temporary storage objects and other dedicated resources you created. Retain shared infrastructure.

[ADF notebook activity](https://learn.microsoft.com/en-us/azure/data-factory/transform-data-databricks-notebook) · [Glue job parameters](https://docs.aws.amazon.com/glue/latest/dg/aws-glue-api-crawler-pyspark-extensions-get-resolved-options.html)
