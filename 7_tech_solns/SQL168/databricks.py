# Databricks notebook source
# Use a fresh practice session. Only temporary views are created.
# Build employees as a session-only example table.
spark.sql("""SELECT * FROM VALUES (1,'Ana','IT',120,NULL,'2024-01-01'),(2,'Ben','IT',80,1,'2024-02-01'),(3,'Cara','IT',80,1,'2024-03-01'),(4,'Dev','HR',70,NULL,'2024-01-15'),(5,'Eva','HR',60,4,'2024-04-01'),(6,'Fox',NULL,NULL,1,'2024-05-01') AS sample(id,name,dept,salary,manager_id,hire_date)""").createOrReplaceTempView("employees")

# COMMAND ----------

# Subtract one from the first position of each tie and divide by the row count minus one. A singleton scores zero.
result = spark.sql("""
SELECT name,
       salary,
       ROUND(PERCENT_RANK() OVER(
                                 ORDER BY salary), 2) AS pr
FROM employees
WHERE salary IS NOT NULL
ORDER BY salary,
         name;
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
    "SQL168",
    result.columns,
    result.collect(),
    {
        "columns": ["name", "salary", "pr"],
        "rows": [
            ["Eva", 60, 0.0],
            ["Dev", 70, 0.25],
            ["Ben", 80, 0.5],
            ["Cara", 80, 0.5],
            ["Ana", 120, 1.0],
        ],
    },
)
