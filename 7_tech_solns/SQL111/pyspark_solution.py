from pyspark.sql import functions as F, Window


def solve(sales):
    # Combine every sale into one revenue figure.
    answer = sales.agg(F.sum("amount").alias("revenue"))
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["revenue"])
