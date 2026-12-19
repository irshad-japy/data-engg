"""AWS Glue Spark job. Supply separate S3 input and output prefixes."""

import sys
from awsglue.utils import getResolvedOptions
from awsglue.context import GlueContext
from awsglue.job import Job
from pyspark.context import SparkContext
from pyspark.sql import functions as F, Window


def solve(sales):
    # Sort purchases chronologically and use ID to resolve same-day ties.
    orders = sales.orderBy("customer", "day", "id")
    # Restart the calculation at each customer boundary.
    sequence = Window.partitionBy("customer").orderBy("day", "id")
    # Measure elapsed days since this customer's previous purchase.
    orders = orders.withColumn("gap", F.datediff("day", F.lag("day").over(sequence)))
    # Mark a new session with one. A gap of exactly two days stays in the same session.
    orders = orders.withColumn(
        "starts", F.when(F.col("gap").isNull() | (F.col("gap") > 2), 1).otherwise(0)
    )
    # Start a session at the first order or after a gap greater than two days. Count starts separately per customer.
    answer = orders.withColumn(
        "session_id",
        F.sum("starts").over(sequence.rowsBetween(Window.unboundedPreceding, 0)),
    ).orderBy("customer", "day", "id")
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["customer", "id", "day", "session_id"])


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
