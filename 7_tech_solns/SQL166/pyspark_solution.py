from pyspark.sql import functions as F, Window


def solve(sales):
    # Sort purchases chronologically and use ID to resolve same-day ties.
    orders = sales.orderBy("customer", "day", "id")
    # Restart the calculation at each customer boundary.
    sequence = Window.partitionBy("customer").orderBy("day", "id")
    # Extend the frame through the final purchase so earlier rows can also see the last amount.
    answer = orders.withColumn(
        "last_amount",
        F.last("amount").over(
            sequence.rowsBetween(
                Window.unboundedPreceding, Window.unboundedFollowing
            )
        ),
    ).orderBy("customer", "day", "id")
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["customer", "id", "amount", "last_amount"])
