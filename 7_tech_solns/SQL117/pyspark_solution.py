from pyspark.sql import functions as F, Window


def solve(employees, departments):
    # Start with every employee. Leave the label blank when no department matches.
    answer = employees.join(departments, "dept", "left").orderBy("id")
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["name", "label"])
