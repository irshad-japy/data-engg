from pyspark.sql import functions as F, Window


def solve(employees):
    # Count FIN employees. Return null when the divisor is zero.
    answer = employees.filter("dept='FIN'").agg(
        F.when(F.count("*") > 0, 100 / F.count("*")).alias("metric")
    )
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["metric"])
