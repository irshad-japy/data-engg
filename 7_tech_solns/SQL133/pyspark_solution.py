from pyspark.sql import functions as F, Window


def solve(incoming):
    # Compare all four fields so two versions of Ana survive while identical Ben rows collapse.
    answer = incoming.distinct().orderBy("id", "updated")
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["id", "name", "salary", "updated"])
