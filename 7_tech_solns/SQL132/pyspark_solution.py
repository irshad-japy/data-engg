from pyspark.sql import functions as F, Window


def solve(incoming):
    # Count records for each ID. Keep IDs that occur more than once even if the salaries differ.
    answer = (
        incoming.groupBy("id")
        .agg(F.count("*").alias("n"))
        .filter("n>1")
        .orderBy("id")
    )
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["id", "n"])
