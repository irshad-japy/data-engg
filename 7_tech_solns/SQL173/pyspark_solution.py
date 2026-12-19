from pyspark.sql import functions as F, Window


def solve(incoming):
    # Remove identical copies and select the newest version per ID. Add a stable event key if different updates share a timestamp.
    answer = (
        incoming.distinct()
        .withColumn(
            "position",
            F.row_number().over(Window.partitionBy("id").orderBy(F.desc("updated"))),
        )
        .filter("position=1")
        .orderBy("id")
    )
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["id", "name", "salary", "updated"])
