from pyspark.sql import functions as F, Window


def solve(sales):
    # Each customer and product pair gets a separate subtotal.
    answer = (
        sales.groupBy("customer", "product")
        .agg(F.sum("amount").alias("total"))
        .orderBy("customer", "product")
    )
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["customer", "product", "total"])
