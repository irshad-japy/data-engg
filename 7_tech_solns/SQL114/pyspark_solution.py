from pyspark.sql import functions as F, Window


def solve(employees):
    # Count people per department first. Apply the threshold to the counts.
    answer = (
        employees.filter("dept IS NOT NULL")
        .groupBy("dept")
        .agg(F.count("*").alias("n"))
        .filter("n>=3")
    )
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["dept", "n"])
