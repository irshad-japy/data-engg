from pyspark.sql import functions as F, Window


def solve(employees):
    # Exclude unknown pay, sort highest first and break ties by ID.
    paid = employees.filter("salary IS NOT NULL").orderBy(F.desc("salary"), "id")
    # Add salaries in ascending order. ROWS advances one person at a time while RANGE includes everyone tied at this salary.
    answer = (
        paid.withColumn(
            "row_total",
            F.sum("salary").over(
                Window.orderBy("salary", "id").rowsBetween(
                    Window.unboundedPreceding, 0
                )
            ),
        )
        .withColumn(
            "range_total",
            F.sum("salary").over(
                Window.orderBy("salary").rangeBetween(Window.unboundedPreceding, 0)
            ),
        )
        .orderBy("salary", "id")
    )
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["name", "salary", "row_total", "range_total"])
