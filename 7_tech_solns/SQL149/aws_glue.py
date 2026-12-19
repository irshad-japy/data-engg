"""AWS Glue Spark job. Supply separate S3 input and output prefixes."""

import sys
from awsglue.utils import getResolvedOptions
from awsglue.context import GlueContext
from awsglue.job import Job
from pyspark.context import SparkContext
from pyspark.sql import functions as F, Window


def solve(employees, incoming):
    # Count missing salaries and repeated keys separately. Each repeated key contributes one failure.
    answer = (
        employees.filter("salary IS NULL")
        .agg(
            F.lit("missing_salary").alias("check_name"),
            F.count("*").alias("failures"),
        )
        .union(
            incoming.groupBy("id")
            .count()
            .filter("count>1")
            .agg(F.lit("duplicate_keys"), F.count("*"))
        )
    )
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["check_name", "failures"])


# Read job arguments supplied by the operator.
args = getResolvedOptions(sys.argv, ["JOB_NAME", "INPUT_PATH", "OUTPUT_PATH"])
context = GlueContext(SparkContext.getOrCreate())
spark = context.spark_session
job = Job(context)
job.init(args["JOB_NAME"], args)
source = args["INPUT_PATH"].rstrip("/")
destination = args["OUTPUT_PATH"].rstrip("/")
if (
    not all(
        path.startswith("s3://") and "/" in path[5:]
        for path in [source, destination]
    )
    or source == destination
):
    raise ValueError("Choose separate S3 prefixes within your practice bucket")
# Read employees using named columns and explicit types.
employees = (
    spark.read.option("header", True)
    .schema(
        "id INT, name STRING, dept STRING, salary INT, manager_id INT, hire_date STRING"
    )
    .csv(source + "/employees.csv")
)
# Read incoming using named columns and explicit types.
incoming = (
    spark.read.option("header", True)
    .schema("id INT, name STRING, salary INT, updated STRING")
    .csv(source + "/incoming.csv")
)

# Apply the same DataFrame operations used by the local exercise.
result = solve(employees, incoming)
result.show(truncate=False)
# Never replace a previous practice run. Use a fresh output prefix each time.
result.write.mode("errorifexists").parquet(destination)
job.commit()
