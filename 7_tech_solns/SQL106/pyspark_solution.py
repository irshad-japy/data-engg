from pyspark.sql import functions as F, Window


def solve(employees):
    # Compare the beginning of the name to A ignoring ASCII case.
    answer = employees.filter(F.upper("name").startswith("A"))
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["name"])
