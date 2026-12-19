from pyspark.sql import functions as F, Window


def solve(employees):
    # Trim spaces around each name and convert the letters to capitals.
    answer = employees.withColumn("normalized", F.upper(F.trim("name"))).orderBy(
        "id"
    )
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["id", "normalized"])
