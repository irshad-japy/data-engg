from pyspark.sql import functions as F, Window


def solve(employees):
    # Use a second copy of employees as a manager directory. Preserve top-level managers.
    answer = employees.join(
        employees.select(
            F.col("id").alias("manager_id"), F.col("name").alias("manager")
        ),
        "manager_id",
        "left",
    ).orderBy("id")
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["name", "manager"])
