from pyspark.sql import functions as F, Window


def solve(employees):
    # Exclude unknown pay, sort highest first and break ties by ID.
    paid = employees.filter("salary IS NOT NULL").orderBy(F.desc("salary"), "id")
    # Use the last position of a tie divided by the population. This counts everyone earning at most this salary.
    answer = paid.withColumn(
        "cd", F.round(F.cume_dist().over(Window.orderBy("salary")), 2)
    ).orderBy("salary", "name")
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["name", "salary", "cd"])
