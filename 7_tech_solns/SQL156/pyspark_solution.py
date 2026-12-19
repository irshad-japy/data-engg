from pyspark.sql import functions as F, Window


def solve(employees):
    # Exclude unknown pay, sort highest first and break ties by ID.
    paid = employees.filter("salary IS NOT NULL").orderBy(F.desc("salary"), "id")
    # Count pay levels independently inside each department. Retain ties at either of the top two levels.
    answer = (
        paid.withColumn(
            "dr",
            F.dense_rank().over(
                Window.partitionBy("dept").orderBy(F.desc("salary"))
            ),
        )
        .filter("dr<=2")
        .orderBy("dept", "dr", "name")
    )
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["name", "dept", "salary", "dr"])
