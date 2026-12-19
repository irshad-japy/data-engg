from pyspark.sql import functions as F, Window


def solve(employees, departments):
    # Keep departments whose code never appears on an employee.
    answer = departments.join(employees, "dept", "left_anti").orderBy("dept")
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["dept"])
