from pyspark.sql import functions as F, Window


def solve(sales):
    # Keep one row per customer per active day.
    days = sales.select("customer", "day").distinct()
    # Subtract the day position to obtain a shared key for consecutive days.
    days = days.withColumn(
        "island",
        F.date_sub(
            "day", F.row_number().over(Window.partitionBy("customer").orderBy("day"))
        ),
    )
    # Collapse repeated dates first. Within each streak the date minus its sequence number stays constant. Summarize each streak.
    answer = (
        days.groupBy("customer", "island")
        .agg(
            F.min("day").alias("start_day"),
            F.max("day").alias("end_day"),
            F.count("*").alias("days"),
        )
        .orderBy("customer", "start_day")
    )
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["customer", "start_day", "end_day", "days"])
