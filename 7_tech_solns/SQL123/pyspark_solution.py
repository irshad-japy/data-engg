from pyspark.sql import functions as F, Window


def solve(sales, customers):
    # Keep only customers with no sales match.
    answer = customers.join(sales, "customer", "left_anti")
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["customer"])
