from pyspark.sql import functions as F, Window


def solve(employees):
    # Look for missing codes. An empty string would be a different value.
    answer = employees.filter(F.col("dept").isNull())
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["name"])
