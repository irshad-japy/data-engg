from pyspark.sql import functions as F, Window


def solve(employees):
    # Attach the departmental average to every employee before filtering. Exclude missing department codes.
    answer = (
        employees.filter("dept IS NOT NULL")
        .withColumn("benchmark", F.avg("salary").over(Window.partitionBy("dept")))
        .filter("salary>benchmark")
        .orderBy("id")
    )
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["name", "salary"])
