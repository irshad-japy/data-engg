from pyspark.sql import functions as F, Window


def solve(incoming, target):
    # Stack IDs while keeping every repeated occurrence.
    answer = incoming.select("id").union(target.select("id")).orderBy("id")
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["id"])
