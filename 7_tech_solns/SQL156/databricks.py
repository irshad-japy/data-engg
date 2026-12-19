# Databricks notebook source
# Use a fresh practice session. Only temporary views are created.
# Build employees as a session-only example table.
spark.sql("""SELECT * FROM VALUES (1,'Ana','IT',120,NULL,'2024-01-01'),(2,'Ben','IT',80,1,'2024-02-01'),(3,'Cara','IT',80,1,'2024-03-01'),(4,'Dev','HR',70,NULL,'2024-01-15'),(5,'Eva','HR',60,4,'2024-04-01'),(6,'Fox',NULL,NULL,1,'2024-05-01') AS sample(id,name,dept,salary,manager_id,hire_date)""").createOrReplaceTempView("employees")

# COMMAND ----------

# Count pay levels independently inside each department. Retain ties at either of the top two levels.
result = spark.sql("""
WITH r AS
  (SELECT name,
          dept,
          salary,
          DENSE_RANK() OVER(PARTITION BY dept
                            ORDER BY salary DESC) AS dr
   FROM employees
   WHERE salary IS NOT NULL)
SELECT *
FROM r
WHERE dr <= 2
ORDER BY dept,
         dr,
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
    "SQL156",
    result.columns,
    result.collect(),
    {
        "columns": ["name", "dept", "salary", "dr"],
        "rows": [
            ["Dev", "HR", 70, 1],
            ["Eva", "HR", 60, 2],
            ["Ana", "IT", 120, 1],
            ["Ben", "IT", 80, 2],
            ["Cara", "IT", 80, 2],
        ],
    },
)
