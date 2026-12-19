from pyspark.sql import functions as F, Window


def solve(incoming):
    # Exclude the old watermark and include the new endpoint so adjacent batches do not overlap.
    answer = (
        incoming.filter("updated > '2026-01-01' AND updated <= '2026-01-03'")
        .distinct()
        .orderBy("id")
    )
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["id", "name", "salary", "updated"])
