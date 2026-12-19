from pyspark.sql import functions as F, Window


def solve(employees):
    # Count every person, then count only populated salary values.
    answer = employees.agg(
        F.count("*").alias("staff"), F.count("salary").alias("known")
    )
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["staff", "known"])
