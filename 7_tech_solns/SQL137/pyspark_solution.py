from pyspark.sql import functions as F, Window


def solve(sales):
    # Include January 1 and stop immediately before February 1.
    answer = sales.filter("day >= '2026-01-01' AND day < '2026-02-01'").orderBy("id")
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["id", "day", "amount"])
