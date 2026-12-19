from pyspark.sql import functions as F, Window


def solve(sales):
    # Produce one revenue total per customer.
    totals = sales.groupBy("customer").agg(F.sum("amount").alias("total"))
    # Sum orders by customer first. Compare the combined spend with 150.
    answer = totals.filter("total>150").orderBy("customer")
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["customer", "total"])
