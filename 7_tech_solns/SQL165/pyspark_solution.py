from pyspark.sql import functions as F, Window


def solve(sales):
    # Sort purchases chronologically and use ID to resolve same-day ties.
    orders = sales.orderBy("customer", "day", "id")
    # Restart the calculation at each customer boundary.
    sequence = Window.partitionBy("customer").orderBy("day", "id")
    # Repeat the first purchase amount beside every order for that customer.
    answer = orders.withColumn(
        "first_amount", F.first("amount").over(sequence)
    ).orderBy("customer", "day", "id")
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["customer", "id", "amount", "first_amount"])
