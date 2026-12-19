from pyspark.sql import functions as F, Window


def solve(sales):
    # Sort purchases chronologically and use ID to resolve same-day ties.
    orders = sales.orderBy("customer", "day", "id")
    # Restart the calculation at each customer boundary.
    sequence = Window.partitionBy("customer").orderBy("day", "id")
    # Average this order and up to two earlier orders. Use available rows at the beginning.
    answer = orders.withColumn(
        "moving_avg", F.round(F.avg("amount").over(sequence.rowsBetween(-2, 0)), 2)
    ).orderBy("customer", "day", "id")
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["customer", "id", "amount", "moving_avg"])
