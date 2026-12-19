from pyspark.sql import functions as F, Window


def solve(employees):
    # Exclude unknown pay, sort highest first and break ties by ID.
    paid = employees.filter("salary IS NOT NULL").orderBy(F.desc("salary"), "id")
    # Use the employee ID to order people with identical pay.
    person = Window.orderBy(F.desc("salary"), "id")
    # Equal salaries must stay together for ranking.
    level = Window.orderBy(F.desc("salary"))
    # Use ID only for unique row numbers. Rank by salary alone so equal salaries remain peers.
    answer = (
        paid.withColumn("rn", F.row_number().over(person))
        .withColumn("rnk", F.rank().over(level))
        .withColumn("dr", F.dense_rank().over(level))
        .orderBy("rn")
    )
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["name", "salary", "rn", "rnk", "dr"])
