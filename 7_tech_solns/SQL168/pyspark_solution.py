from pyspark.sql import functions as F, Window


def solve(employees):
    # Exclude unknown pay, sort highest first and break ties by ID.
    paid = employees.filter("salary IS NOT NULL").orderBy(F.desc("salary"), "id")
    # Subtract one from the first position of each tie and divide by the row count minus one. A singleton scores zero.
    answer = paid.withColumn(
        "pr", F.round(F.percent_rank().over(Window.orderBy("salary")), 2)
    ).orderBy("salary", "name")
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["name", "salary", "pr"])
