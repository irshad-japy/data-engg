from pyspark.sql import functions as F, Window


def solve(sales, customers):
    # Keep all customers and count only populated order IDs. Customer C must have zero orders.
    answer = (
        customers.join(sales, "customer", "left")
        .groupBy("customer")
        .agg(F.count("id").alias("orders"))
        .orderBy("customer")
    )
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["customer", "orders"])
