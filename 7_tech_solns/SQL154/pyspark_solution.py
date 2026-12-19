from pyspark.sql import functions as F, Window


def solve(employees):
    # Exclude unknown pay, sort highest first and break ties by ID.
    paid = employees.filter("salary IS NOT NULL").orderBy(F.desc("salary"), "id")
    # Equal salaries must stay together for ranking.
    level = Window.orderBy(F.desc("salary"))
    # Count distinct pay levels. After two people at rank 2 the next level is 3.
    answer = paid.withColumn("rnk", F.dense_rank().over(level)).orderBy(
        "rnk", "name"
    )
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["name", "salary", "rnk"])
