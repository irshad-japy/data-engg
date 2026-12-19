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
    # Broadcast each department total back to the people in that department.
    department_sum = F.sum("salary").over(Window.partitionBy("dept"))
    # Divide each salary by its own department total. Guard a zero total and round the percentage.
    answer = (
        paid.withColumn("total", department_sum)
        .withColumn(
            "pct",
            F.when(
                F.col("total") != 0,
                F.round(100 * F.col("salary") / F.col("total"), 2),
            ),
        )
        .orderBy("dept", "id")
    )
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["name", "dept", "pct"])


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
