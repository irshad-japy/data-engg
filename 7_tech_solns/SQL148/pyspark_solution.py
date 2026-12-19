from pyspark.sql import functions as F, Window


def solve(incoming):
    # For ID 1 use the following update as the exclusive end of each version. The newest version stays open.
    answer = (
        incoming.distinct()
        .filter("id=1")
        .withColumnRenamed("updated", "valid_from")
        .withColumn(
            "valid_to",
            F.lead("valid_from").over(
                Window.partitionBy("id").orderBy("valid_from")
            ),
        )
        .orderBy("valid_from")
    )
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["id", "name", "salary", "valid_from", "valid_to"])
