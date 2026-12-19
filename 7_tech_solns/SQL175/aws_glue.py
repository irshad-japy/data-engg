"""AWS Glue Spark job. Supply separate S3 input and output prefixes."""

import sys
from awsglue.utils import getResolvedOptions
from awsglue.context import GlueContext
from awsglue.job import Job
from pyspark.context import SparkContext
from pyspark.sql import functions as F, Window


def solve(sales):
    # Keep one row per customer per active day.
    days = sales.select("customer", "day").distinct()
    # Subtract the day position to obtain a shared key for consecutive days.
    days = days.withColumn(
        "island",
        F.date_sub(
            "day", F.row_number().over(Window.partitionBy("customer").orderBy("day"))
        ),
    )
    # Collapse repeated dates first. Within each streak the date minus its sequence number stays constant. Summarize each streak.
    answer = (
        days.groupBy("customer", "island")
        .agg(
            F.min("day").alias("start_day"),
            F.max("day").alias("end_day"),
            F.count("*").alias("days"),
        )
        .orderBy("customer", "start_day")
    )
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["customer", "start_day", "end_day", "days"])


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
# Read sales using named columns and explicit types.
sales = (
    spark.read.option("header", True)
    .schema("id INT, customer STRING, product STRING, day STRING, amount INT")
    .csv(source + "/sales.csv")
)

# Apply the same DataFrame operations used by the local exercise.
result = solve(sales)
result.show(truncate=False)
# Never replace a previous practice run. Use a fresh output prefix each time.
result.write.mode("errorifexists").parquet(destination)
job.commit()
