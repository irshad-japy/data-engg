from pyspark.sql import functions as F, Window


def solve(sales):
    # Produce one revenue total per customer.
    totals = sales.groupBy("customer").agg(F.sum("amount").alias("total"))
    # Compare raw revenue with the sum of customer totals. A nonzero difference signals a mismatch.
    answer = (
        sales.agg(F.sum("amount").alias("source_total"))
        .crossJoin(totals.agg(F.sum("total").alias("grouped_total")))
        .withColumn("difference", F.col("source_total") - F.col("grouped_total"))
    )
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["source_total", "grouped_total", "difference"])
