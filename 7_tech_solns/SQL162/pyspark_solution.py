from pyspark.sql import functions as F, Window


def solve(sales):
    # Sort purchases chronologically and use ID to resolve same-day ties.
    orders = sales.orderBy("customer", "day", "id")
    # Restart the calculation at each customer boundary.
    sequence = Window.partitionBy("customer").orderBy("day", "id")
    # Accumulate amounts from the first customer order through the current row. Restart for B.
    answer = orders.withColumn(
        "running",
        F.sum("amount").over(sequence.rowsBetween(Window.unboundedPreceding, 0)),
    ).orderBy("customer", "day", "id")
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["customer", "id", "amount", "running"])
