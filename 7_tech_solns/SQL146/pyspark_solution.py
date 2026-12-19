from pyspark.sql import functions as F, Window


def solve(incoming, target):
    # Repeat the newest date beside every row with the same ID.
    newest = F.max("updated").over(Window.partitionBy("id"))
    # Keep rows at that date and remove exact copies.
    latest = (
        incoming.withColumn("newest", newest)
        .filter("updated=newest")
        .select("id", "name", "salary")
        .distinct()
    )
    # Join latest pay to existing IDs. Keep only known salaries that changed, excluding new IDs.
    answer = (
        latest.select("id", F.col("salary").alias("new_salary"))
        .join(target.select("id", F.col("salary").alias("old_salary")), "id")
        .filter("new_salary<>old_salary")
        .orderBy("id")
    )
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["id", "old_salary", "new_salary"])
