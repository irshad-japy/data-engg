from pyspark.sql import functions as F, Window


def solve(employees, departments):
    # Keep unmatched rows from both sides. Show only the department code from the lookup table.
    answer = (
        employees.alias("e")
        .join(departments.alias("d"), F.col("e.dept") == F.col("d.dept"), "outer")
        .select("name", "d.dept")
        .orderBy("name", "dept")
    )
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["name", "dept"])
