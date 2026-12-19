from pyspark.sql import functions as F, Window


def solve(sales, customers):
    # Build a distinct product list before pairing every customer with every product.
    answer = customers.crossJoin(sales.select("product").distinct()).orderBy(
        "customer", "product"
    )
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["customer", "product"])
