from pyspark.sql import functions as F, Window


def solve(employees):
    # Exclude unknown pay, sort highest first and break ties by ID.
    paid = employees.filter("salary IS NOT NULL").orderBy(F.desc("salary"), "id")
    # Broadcast each department total back to the people in that department.
    department_sum = F.sum("salary").over(Window.partitionBy("dept"))
    # Divide each salary by its own department total. Guard a zero total and round the percentage.
    answer = (
        paid.withColumn("total", department_sum)
        .withColumn(
            "pct",
            F.when(
                F.col("total") != 0,
                F.round(100 * F.col("salary") / F.col("total"), 2),
            ),
        )
        .orderBy("dept", "id")
    )
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["name", "dept", "pct"])
