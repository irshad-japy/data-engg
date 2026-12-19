# Databricks notebook source
# Use a fresh practice session. Only temporary views are created.
# Build incoming as a session-only example table.
spark.sql("""SELECT * FROM VALUES (1,'Ana',100,'2026-01-01'),(1,'Ana',120,'2026-01-02'),(2,'Ben',80,'2026-01-01'),(2,'Ben',80,'2026-01-01'),(7,'Gia',95,'2026-01-03') AS sample(id,name,salary,updated)""").createOrReplaceTempView("incoming")
# Build target as a session-only example table.
spark.sql("""SELECT * FROM VALUES (1,'Ana',100),(2,'Ben',80),(8,'Hal',50) AS sample(id,name,salary)""").createOrReplaceTempView("target")

# COMMAND ----------

# Stack IDs while keeping every repeated occurrence.
result = spark.sql("""
SELECT id
FROM incoming
UNION ALL
SELECT id
FROM target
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
    "SQL125",
    result.columns,
    result.collect(),
    {"columns": ["id"], "rows": [[1], [1], [1], [2], [2], [2], [7], [8]]},
)
