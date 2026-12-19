"""AWS Glue Spark job. Supply separate S3 input and output prefixes."""

import sys
from awsglue.utils import getResolvedOptions
from awsglue.context import GlueContext
from awsglue.job import Job
from pyspark.context import SparkContext
from pyspark.sql import functions as F, Window


def solve(sales, customers):
    # Keep all customers and count only populated order IDs. Customer C must have zero orders.
    answer = (
        customers.join(sales, "customer", "left")
        .groupBy("customer")
        .agg(F.count("id").alias("orders"))
        .orderBy("customer")
    )
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["customer", "orders"])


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
# Read customers using named columns and explicit types.
customers = (
    spark.read.option("header", True)
    .schema("customer STRING, city STRING")
    .csv(source + "/customers.csv")
)

# Apply the same DataFrame operations used by the local exercise.
result = solve(sales, customers)
result.show(truncate=False)
# Never replace a previous practice run. Use a fresh output prefix each time.
result.write.mode("errorifexists").parquet(destination)
job.commit()
