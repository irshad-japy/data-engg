from pyspark.sql import functions as F, Window


def solve(incoming):
    # Repeat the newest date beside every row with the same ID.
    newest = F.max("updated").over(Window.partitionBy("id"))
    # Keep rows at that date and remove exact copies.
    latest = (
        incoming.withColumn("newest", newest)
        .filter("updated=newest")
        .select("id", "name", "salary")
        .distinct()
    )
    # Find the maximum update date within each ID. Keep distinct rows on that date.
    answer = latest.orderBy("id")
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["id", "name", "salary"])
