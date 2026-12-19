from pyspark.sql import functions as F, Window


def solve(employees):
    # Average known pay separately for each named department.
    answer = (
        employees.filter("dept IS NOT NULL")
        .groupBy("dept")
        .agg(F.avg("salary").alias("avg_salary"))
        .orderBy("dept")
    )
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["dept", "avg_salary"])
