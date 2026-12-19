"""AWS Glue Spark job. Supply separate S3 input and output prefixes."""

import sys
from awsglue.utils import getResolvedOptions
from awsglue.context import GlueContext
from awsglue.job import Job
from pyspark.context import SparkContext
from pyspark.sql import functions as F, Window


def solve(incoming, target):
    # Repeat the newest date beside every row with the same ID.
    newest = F.max("updated").over(Window.partitionBy("id"))
    # Keep rows at that date and remove exact copies.
    latest = (
        incoming.withColumn("newest", newest)
        .filter("updated=newest")
        .select("id", "name", "salary")
        .distinct()
    )
    # Join latest pay to existing IDs. Keep only known salaries that changed, excluding new IDs.
    answer = (
        latest.select("id", F.col("salary").alias("new_salary"))
        .join(target.select("id", F.col("salary").alias("old_salary")), "id")
        .filter("new_salary<>old_salary")
        .orderBy("id")
    )
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["id", "old_salary", "new_salary"])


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
# Read incoming using named columns and explicit types.
incoming = (
    spark.read.option("header", True)
    .schema("id INT, name STRING, salary INT, updated STRING")
    .csv(source + "/incoming.csv")
)
# Read target using named columns and explicit types.
target = (
    spark.read.option("header", True)
    .schema("id INT, name STRING, salary INT")
    .csv(source + "/target.csv")
)

# Apply the same DataFrame operations used by the local exercise.
result = solve(incoming, target)
result.show(truncate=False)
# Never replace a previous practice run. Use a fresh output prefix each time.
result.write.mode("errorifexists").parquet(destination)
job.commit()
