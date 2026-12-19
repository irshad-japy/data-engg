from pyspark.sql import functions as F, Window


def solve(sales):
    # Subtract January 1 from each sale date. The starting day has offset zero.
    answer = sales.withColumn(
        "days", F.datediff("day", F.lit("2026-01-01"))
    ).orderBy("id")
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["id", "days"])
