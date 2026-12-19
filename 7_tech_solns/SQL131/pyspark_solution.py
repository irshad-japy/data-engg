from pyspark.sql import functions as F, Window


def solve(employees):
    # Exclude unknown pay, sort highest first and break ties by ID.
    paid = employees.filter("salary IS NOT NULL").orderBy(F.desc("salary"), "id")
    # Count distinct pay levels. Skip the first two and take one value. Both 80s consume just one position.
    answer = (
        paid.select("salary").distinct().orderBy(F.desc("salary")).offset(2).limit(1)
    )
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["salary"])
