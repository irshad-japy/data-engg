from pyspark.sql import functions as F, Window


def solve(employees):
    # Include both ends of the 60 to 80 interval.
    answer = employees.filter(F.col("salary").between(60, 80)).orderBy("id")
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["name", "salary"])
