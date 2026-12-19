from pyspark.sql import functions as F, Window


def solve(employees):
    # Exclude unknown pay, sort highest first and break ties by ID.
    paid = employees.filter("salary IS NOT NULL").orderBy(F.desc("salary"), "id")
    # Restart numbering for every department. Keep its first person after sorting by pay and ID.
    answer = (
        paid.withColumn(
            "rn",
            F.row_number().over(
                Window.partitionBy("dept").orderBy(F.desc("salary"), "id")
            ),
        )
        .filter("rn=1")
        .orderBy("dept")
    )
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["name", "dept", "salary", "rn"])
