from pyspark.sql import functions as F, Window


def solve(employees):
    # Drop unknown departments before taking one copy of each code.
    answer = employees.select("dept").na.drop().distinct().orderBy("dept")
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["dept"])
