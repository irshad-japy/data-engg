from pyspark.sql import functions as F, Window


def solve(employees):
    # Exclude unknown pay, sort highest first and break ties by ID.
    paid = employees.filter("salary IS NOT NULL").orderBy(F.desc("salary"), "id")
    # Remove the highest pay level. The largest remaining value is second, or null if none remains.
    answer = (
        paid.select("salary")
        .distinct()
        .orderBy(F.desc("salary"))
        .limit(2)
        .agg(F.when(F.count("*") == 2, F.min("salary")).alias("second_salary"))
    )
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["second_salary"])
