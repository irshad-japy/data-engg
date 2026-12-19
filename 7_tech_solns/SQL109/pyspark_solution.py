from pyspark.sql import functions as F, Window


def solve(employees):
    # Give missing pay its own label before classifying known salaries.
    answer = employees.withColumn(
        "band",
        F.when(F.col("salary").isNull(), "Unknown")
        .when(F.col("salary") >= 100, "High")
        .otherwise("Standard"),
    ).orderBy("id")
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["name", "band"])
