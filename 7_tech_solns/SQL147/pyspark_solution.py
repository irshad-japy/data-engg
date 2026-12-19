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
    # Combine latest incoming versions with untouched target IDs. Preview the merged state without writing to the target.
    answer = latest.unionByName(target.join(latest, "id", "left_anti")).orderBy("id")
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["id", "name", "salary"])
