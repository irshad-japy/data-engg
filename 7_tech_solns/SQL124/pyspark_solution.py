from pyspark.sql import functions as F, Window


def solve(incoming, target):
    # Stack both lists and remove repeated IDs.
    answer = (
        incoming.select("id").union(target.select("id")).distinct().orderBy("id")
    )
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["id"])
