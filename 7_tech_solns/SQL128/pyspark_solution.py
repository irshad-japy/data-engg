from pyspark.sql import functions as F, Window


def solve(employees):
    # Compare each known salary with the single company average.
    answer = (
        employees.crossJoin(employees.agg(F.avg("salary").alias("benchmark")))
        .filter("salary>benchmark")
        .orderBy("id")
    )
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["name", "salary"])
