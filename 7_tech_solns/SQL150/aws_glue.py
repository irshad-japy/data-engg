"""AWS Glue Spark job. Supply separate S3 input and output prefixes."""

import sys
from awsglue.utils import getResolvedOptions
from awsglue.context import GlueContext
from awsglue.job import Job
from pyspark.context import SparkContext
from pyspark.sql import functions as F, Window


def solve(sales):
    # Produce one revenue total per customer.
    totals = sales.groupBy("customer").agg(F.sum("amount").alias("total"))
    # Compare raw revenue with the sum of customer totals. A nonzero difference signals a mismatch.
    answer = (
        sales.agg(F.sum("amount").alias("source_total"))
        .crossJoin(totals.agg(F.sum("total").alias("grouped_total")))
        .withColumn("difference", F.col("source_total") - F.col("grouped_total"))
    )
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["source_total", "grouped_total", "difference"])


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
