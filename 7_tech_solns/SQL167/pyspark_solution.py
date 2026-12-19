from pyspark.sql import functions as F, Window


def solve(employees):
    # Exclude unknown pay, sort highest first and break ties by ID.
    paid = employees.filter("salary IS NOT NULL").orderBy(F.desc("salary"), "id")
    # Use the employee ID to order people with identical pay.
    person = Window.orderBy(F.desc("salary"), "id")
    # Split sorted people into four balanced groups. Give any extra rows to the earliest groups.
    answer = paid.withColumn("bucket", F.ntile(4).over(person)).orderBy(
        "bucket", F.desc("salary"), "id"
    )
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["name", "salary", "bucket"])
