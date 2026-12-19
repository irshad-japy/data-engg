from pyspark.sql import functions as F, Window


def solve(employees):
    # Keep employees in either listed department.
    answer = employees.filter("dept IN ('IT','HR')").orderBy("id")
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["name", "dept"])
