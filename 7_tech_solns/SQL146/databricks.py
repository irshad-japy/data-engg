# Databricks notebook source
# Use a fresh practice session. Only temporary views are created.
# Build incoming as a session-only example table.
spark.sql("""SELECT * FROM VALUES (1,'Ana',100,'2026-01-01'),(1,'Ana',120,'2026-01-02'),(2,'Ben',80,'2026-01-01'),(2,'Ben',80,'2026-01-01'),(7,'Gia',95,'2026-01-03') AS sample(id,name,salary,updated)""").createOrReplaceTempView("incoming")
# Build target as a session-only example table.
spark.sql("""SELECT * FROM VALUES (1,'Ana',100),(2,'Ben',80),(8,'Hal',50) AS sample(id,name,salary)""").createOrReplaceTempView("target")

# COMMAND ----------

# Join latest pay to existing IDs. Keep only known salaries that changed, excluding new IDs.
result = spark.sql("""
WITH latest AS
  (SELECT DISTINCT i.id,
                   i.salary
   FROM incoming i
   JOIN
     (SELECT id,
             MAX(updated) AS newest
      FROM incoming
      GROUP BY id) x ON x.id = i.id
   AND x.newest = i.updated)
SELECT l.id,
       t.salary AS old_salary,
       l.salary AS new_salary
FROM latest l
JOIN target t ON l.id = t.id
WHERE l.salary <> t.salary
ORDER BY l.id;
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
    "SQL146",
    result.columns,
    result.collect(),
    {"columns": ["id", "old_salary", "new_salary"], "rows": [[1, 100, 120]]},
)
