from pyspark.sql import functions as F, Window


def solve(employees):
    # Exclude unknown pay, sort highest first and break ties by ID.
    paid = employees.filter("salary IS NOT NULL").orderBy(F.desc("salary"), "id")
    # Broadcast each department total back to the people in that department.
    department_sum = F.sum("salary").over(Window.partitionBy("dept"))
    # Attach the departmental total to every paid employee without collapsing individual rows.
    answer = paid.withColumn("dept_total", department_sum).orderBy("dept", "id")
    # Return the requested columns in the same order as the SQL result.
    return answer.select(*["name", "dept", "salary", "dept_total"])
