# Databricks notebook source
# Use a fresh practice session. Only temporary views are created.
# Build employees as a session-only example table.
spark.sql("""SELECT * FROM VALUES (1,'Ana','IT',120,NULL,'2024-01-01'),(2,'Ben','IT',80,1,'2024-02-01'),(3,'Cara','IT',80,1,'2024-03-01'),(4,'Dev','HR',70,NULL,'2024-01-15'),(5,'Eva','HR',60,4,'2024-04-01'),(6,'Fox',NULL,NULL,1,'2024-05-01') AS sample(id,name,dept,salary,manager_id,hire_date)""").createOrReplaceTempView("employees")

# COMMAND ----------

# Give missing pay its own label before classifying known salaries.
result = spark.sql("""
SELECT name,
       CASE
           WHEN salary IS NULL THEN 'Unknown'
           WHEN salary >= 100 THEN 'High'
           ELSE 'Standard'
       END AS band
FROM employees
ORDER BY id;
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
    "SQL109",
    result.columns,
    result.collect(),
    {
        "columns": ["name", "band"],
        "rows": [
            ["Ana", "High"],
            ["Ben", "Standard"],
            ["Cara", "Standard"],
            ["Dev", "Standard"],
            ["Eva", "Standard"],
            ["Fox", "Unknown"],
        ],
    },
)
