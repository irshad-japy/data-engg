from pyspark.sql import functions as F, Window


def solve(sales, customers):
    # Test whether at least one sale exists. Multiple orders still produce one customer.
    answer = customers.join(sales, "customer", "left_semi").orderBy("customer")
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["customer"])
