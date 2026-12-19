from pyspark.sql import functions as F, Window


def solve(employees, incoming):
    # Count missing salaries and repeated keys separately. Each repeated key contributes one failure.
    answer = (
        employees.filter("salary IS NULL")
        .agg(
            F.lit("missing_salary").alias("check_name"),
            F.count("*").alias("failures"),
        )
        .union(
            incoming.groupBy("id")
            .count()
            .filter("count>1")
            .agg(F.lit("duplicate_keys"), F.count("*"))
        )
    )
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["check_name", "failures"])
