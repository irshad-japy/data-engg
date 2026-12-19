# Databricks notebook source
# Use a fresh practice session. Only temporary views are created.
# Build incoming as a session-only example table.
spark.sql("""SELECT * FROM VALUES (1,'Ana',100,'2026-01-01'),(1,'Ana',120,'2026-01-02'),(2,'Ben',80,'2026-01-01'),(2,'Ben',80,'2026-01-01'),(7,'Gia',95,'2026-01-03') AS sample(id,name,salary,updated)""").createOrReplaceTempView("incoming")

# COMMAND ----------

# For ID 1 use the following update as the exclusive end of each version. The newest version stays open.
result = spark.sql("""
SELECT id,
       name,
       salary,
       updated AS valid_from,
       LEAD(updated) OVER(PARTITION BY id
                          ORDER BY updated) AS valid_to
FROM
  (SELECT DISTINCT *
   FROM incoming)
WHERE id = 1
ORDER BY updated;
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
    "SQL148",
    result.columns,
    result.collect(),
    {
        "columns": ["id", "name", "salary", "valid_from", "valid_to"],
        "rows": [
            [1, "Ana", 100, "2026-01-01", "2026-01-02"],
            [1, "Ana", 120, "2026-01-02", None],
        ],
    },
)
