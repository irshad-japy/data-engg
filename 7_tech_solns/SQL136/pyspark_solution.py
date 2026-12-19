from pyspark.sql import functions as F, Window


def solve(sales):
    # Use the year and month together so January in different years stays separate.
    answer = (
        sales.groupBy(F.substring("day", 1, 7).alias("month"))
        .agg(F.sum("amount").alias("total"))
        .orderBy("month")
    )
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["month", "total"])
