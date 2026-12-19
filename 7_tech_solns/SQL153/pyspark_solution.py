from pyspark.sql import functions as F, Window


def solve(employees):
    # Exclude unknown pay, sort highest first and break ties by ID.
    paid = employees.filter("salary IS NOT NULL").orderBy(F.desc("salary"), "id")
    # Equal salaries must stay together for ranking.
    level = Window.orderBy(F.desc("salary"))
    # Give tied people the same first position. Two people at rank 2 push Dev to rank 4.
    answer = paid.withColumn("rnk", F.rank().over(level)).orderBy("rnk", "name")
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["name", "salary", "rnk"])
