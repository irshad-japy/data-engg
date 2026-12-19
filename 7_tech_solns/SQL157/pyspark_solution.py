from pyspark.sql import functions as F, Window


def solve(employees):
    # Exclude unknown pay, sort highest first and break ties by ID.
    paid = employees.filter("salary IS NOT NULL").orderBy(F.desc("salary"), "id")
    # Equal salaries must stay together for ranking.
    level = Window.orderBy(F.desc("salary"))
    # Select every person at the second distinct pay level. Both Ben and Cara qualify.
    answer = (
        paid.withColumn("dr", F.dense_rank().over(level))
        .filter("dr=2")
        .orderBy("name")
    )
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["name", "salary", "dr"])
