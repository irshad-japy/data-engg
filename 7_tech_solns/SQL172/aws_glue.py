"""AWS Glue Spark job. Supply separate S3 input and output prefixes."""

import sys
from awsglue.utils import getResolvedOptions
from awsglue.context import GlueContext
from awsglue.job import Job
from pyspark.context import SparkContext
from pyspark.sql import functions as F, Window


def solve(employees):
    # Exclude unknown pay, sort highest first and break ties by ID.
    paid = employees.filter("salary IS NOT NULL").orderBy(F.desc("salary"), "id")
    # Add salaries in ascending order. ROWS advances one person at a time while RANGE includes everyone tied at this salary.
    answer = (
        paid.withColumn(
            "row_total",
            F.sum("salary").over(
                Window.orderBy("salary", "id").rowsBetween(
                    Window.unboundedPreceding, 0
                )
            ),
        )
        .withColumn(
            "range_total",
            F.sum("salary").over(
                Window.orderBy("salary").rangeBetween(Window.unboundedPreceding, 0)
            ),
        )
        .orderBy("salary", "id")
    )
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["name", "salary", "row_total", "range_total"])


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

# Apply the same DataFrame operations used by the local exercise.
result = solve(employees)
result.show(truncate=False)
# Never replace a previous practice run. Use a fresh output prefix each time.
result.write.mode("errorifexists").parquet(destination)
job.commit()
