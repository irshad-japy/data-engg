from pyspark.sql import functions as F, Window


def solve(sales):
    # Divide each product subtotal by total revenue across all products. Convert to percentages before rounding.
    answer = (
        sales.groupBy("product")
        .agg(F.sum("amount").alias("subtotal"))
        .withColumn(
            "pct",
            F.round(
                100
                * F.col("subtotal")
                / F.sum("subtotal").over(Window.partitionBy()),
                2,
            ),
        )
        .orderBy("product")
    )
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["product", "pct"])
