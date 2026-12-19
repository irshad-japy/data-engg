from pyspark.sql import functions as F, Window


def solve(incoming, target):
    # Keep each shared ID once.
    answer = incoming.select("id").intersect(target.select("id")).orderBy("id")
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["id"])
