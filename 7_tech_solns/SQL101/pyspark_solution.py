from pyspark.sql import functions as F, Window


def solve(employees):
    # Keep salaries at or above 80, including both employees on the boundary.
    answer = employees.filter("salary >= 80").orderBy("id")
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["name", "salary"])
