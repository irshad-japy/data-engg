from pyspark.sql import functions as F, Window


def solve(sales):
    # Sort purchases chronologically and use ID to resolve same-day ties.
    orders = sales.orderBy("customer", "day", "id")
    # Restart the calculation at each customer boundary.
    sequence = Window.partitionBy("customer").orderBy("day", "id")
    # Measure elapsed days since this customer's previous purchase.
    orders = orders.withColumn("gap", F.datediff("day", F.lag("day").over(sequence)))
    # Mark a new session with one. A gap of exactly two days stays in the same session.
    orders = orders.withColumn(
        "starts", F.when(F.col("gap").isNull() | (F.col("gap") > 2), 1).otherwise(0)
    )
    # Start a session at the first order or after a gap greater than two days. Count starts separately per customer.
    answer = orders.withColumn(
        "session_id",
        F.sum("starts").over(sequence.rowsBetween(Window.unboundedPreceding, 0)),
    ).orderBy("customer", "day", "id")
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["customer", "id", "day", "session_id"])
