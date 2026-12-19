from pyspark.sql import functions as F, Window


def solve(sales):
    # Give each product its own amount column. Insert zero for other products before summing by customer.
    answer = (
        sales.groupBy("customer")
        .agg(
            *[
                F.sum(
                    F.when(F.col("product") == key, F.col("amount")).otherwise(0)
                ).alias(key.lower())
                for key in ["P1", "P2"]
            ]
        )
        .orderBy("customer")
    )
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["customer", "p1", "p2"])
