from pyspark.sql import functions as F, Window


def solve(employees):
    # Display zero for a missing salary while leaving the source unchanged.
    answer = employees.withColumn(
        "salary_display", F.coalesce("salary", F.lit(0))
    ).orderBy("id")
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["name", "salary_display"])
