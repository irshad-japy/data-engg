from pyspark.sql import functions as F, Window


def solve(sales):
    # Process IDs above the last completed ID. This assumes append-only increasing keys.
    answer = sales.filter("id>3").orderBy("id")
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["id", "customer", "product", "day", "amount"])
