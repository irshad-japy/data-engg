# Databricks notebook source
# Use a fresh practice session. Only temporary views are created.
# Build employees as a session-only example table.
spark.sql("""SELECT * FROM VALUES (1,'Ana','IT',120,NULL,'2024-01-01'),(2,'Ben','IT',80,1,'2024-02-01'),(3,'Cara','IT',80,1,'2024-03-01'),(4,'Dev','HR',70,NULL,'2024-01-15'),(5,'Eva','HR',60,4,'2024-04-01'),(6,'Fox',NULL,NULL,1,'2024-05-01') AS sample(id,name,dept,salary,manager_id,hire_date)""").createOrReplaceTempView("employees")

# COMMAND ----------

# Divide each salary by its own department total. Guard a zero total and round the percentage.
result = spark.sql("""
SELECT name,
       dept,
       ROUND(100.0 * salary / NULLIF(SUM(salary) OVER(PARTITION BY dept), 0), 2) AS pct
FROM employees
WHERE salary IS NOT NULL
ORDER BY dept,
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
    "SQL171",
    result.columns,
    result.collect(),
    {
        "columns": ["name", "dept", "pct"],
        "rows": [
            ["Dev", "HR", 53.85],
            ["Eva", "HR", 46.15],
            ["Ana", "IT", 42.86],
            ["Ben", "IT", 28.57],
            ["Cara", "IT", 28.57],
        ],
    },
)
