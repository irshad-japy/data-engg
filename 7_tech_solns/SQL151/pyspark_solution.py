from pyspark.sql import functions as F, Window


def solve(employees):
    # Exclude unknown pay, sort highest first and break ties by ID.
    paid = employees.filter("salary IS NOT NULL").orderBy(F.desc("salary"), "id")
    # Use the employee ID to order people with identical pay.
    person = Window.orderBy(F.desc("salary"), "id")
    # Number people from one. Use ID to put Ben before Cara when salaries tie.
    answer = paid.withColumn("rn", F.row_number().over(person)).orderBy("rn")
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["name", "salary", "rn"])
