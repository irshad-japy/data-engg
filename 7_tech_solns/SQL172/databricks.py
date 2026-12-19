# Databricks notebook source
# Use a fresh practice session. Only temporary views are created.
# Build employees as a session-only example table.
spark.sql("""SELECT * FROM VALUES (1,'Ana','IT',120,NULL,'2024-01-01'),(2,'Ben','IT',80,1,'2024-02-01'),(3,'Cara','IT',80,1,'2024-03-01'),(4,'Dev','HR',70,NULL,'2024-01-15'),(5,'Eva','HR',60,4,'2024-04-01'),(6,'Fox',NULL,NULL,1,'2024-05-01') AS sample(id,name,dept,salary,manager_id,hire_date)""").createOrReplaceTempView("employees")

# COMMAND ----------

# Add salaries in ascending order. ROWS advances one person at a time while RANGE includes everyone tied at this salary.
result = spark.sql("""
SELECT name,
       salary,
       SUM(salary) OVER(
                        ORDER BY salary, id ROWS UNBOUNDED PRECEDING) AS row_total,
       SUM(salary) OVER(
                        ORDER BY salary RANGE UNBOUNDED PRECEDING) AS range_total
FROM employees
WHERE salary IS NOT NULL
ORDER BY salary,
         id;
""")
display(result)

# COMMAND ----------

# This tiny teaching sample fits in memory. Compare values as well as row count.
from decimal import Decimal


def validate(label, columns, rows, expected):
    def normalize(row):
        return [
            round(float(v), 7) if isinstance(v, (Decimal, float)) else v for v in row
        ]

    actual = list(map(normalize, rows))
    if list(columns) != expected["columns"] or actual != list(
        map(normalize, expected["rows"])
    ):
        raise ValueError(f"{label}: {columns} {actual} expected {expected}")
    print(label, "PASS", list(columns), actual)


validate(
    "SQL172",
    result.columns,
    result.collect(),
    {
        "columns": ["name", "salary", "row_total", "range_total"],
        "rows": [
            ["Eva", 60, 60, 60],
            ["Dev", 70, 130, 130],
            ["Ben", 80, 210, 290],
            ["Cara", 80, 290, 290],
            ["Ana", 120, 410, 410],
        ],
    },
)
