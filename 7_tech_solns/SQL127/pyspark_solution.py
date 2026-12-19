from pyspark.sql import functions as F, Window


def solve(incoming, target):
    # Find incoming IDs absent from the target and remove duplicates.
    answer = incoming.select("id").subtract(target.select("id")).orderBy("id")
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["id"])
