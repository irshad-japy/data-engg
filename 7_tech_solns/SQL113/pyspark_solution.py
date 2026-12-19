from pyspark.sql import functions as F, Window


def solve(employees):
    # Find the smallest and largest known salaries in one pass.
    answer = employees.agg(
        F.min("salary").alias("low"), F.max("salary").alias("high")
    )
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["low", "high"])
