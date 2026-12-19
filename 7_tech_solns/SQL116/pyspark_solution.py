from pyspark.sql import functions as F, Window


def solve(employees, departments):
    # Match department codes and exclude employees with no matching row.
    answer = employees.join(departments, "dept").orderBy("id")
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["name", "label"])
