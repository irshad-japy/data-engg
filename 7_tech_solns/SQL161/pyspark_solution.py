from pyspark.sql import functions as F, Window


def solve(sales):
    # Sort purchases chronologically and use ID to resolve same-day ties.
    orders = sales.orderBy("customer", "day", "id")
    # Restart the calculation at each customer boundary.
    sequence = Window.partitionBy("customer").orderBy("day", "id")
    # Fetch the preceding order amount for the denominator.
    orders = orders.withColumn("previous", F.lag("amount").over(sequence))
    # Divide the change by the previous amount. Skip zero denominators and round the percentage.
    answer = orders.withColumn(
        "pct",
        F.when(
            F.col("previous") != 0,
            F.round(
                100 * (F.col("amount") - F.col("previous")) / F.col("previous"), 2
            ),
        ),
    ).orderBy("customer", "day", "id")
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["customer", "id", "pct"])
