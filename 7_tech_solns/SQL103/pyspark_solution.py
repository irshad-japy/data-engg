from pyspark.sql import functions as F, Window


def solve(employees):
    # Exclude unknown pay, sort highest first and break ties by ID.
    paid = employees.filter("salary IS NOT NULL").orderBy(F.desc("salary"), "id")
    # Take two people. Break a salary tie by choosing the smaller employee ID first.
    answer = paid.limit(2)
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["name", "salary"])
