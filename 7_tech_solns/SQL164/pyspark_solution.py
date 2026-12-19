from pyspark.sql import functions as F, Window


def solve(sales):
    # Sort purchases chronologically and use ID to resolve same-day ties.
    orders = sales.orderBy("customer", "day", "id")
    # Average orders from the current calendar date and six prior days. B’s February order excludes January.
    answer = orders.withColumn(
        "avg7",
        F.round(
            F.avg("amount").over(
                Window.partitionBy("customer")
                .orderBy(F.datediff("day", F.lit("1970-01-01")))
                .rangeBetween(-6, 0)
            ),
            2,
        ),
    ).orderBy("customer", "day", "id")
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["customer", "id", "day", "avg7"])
