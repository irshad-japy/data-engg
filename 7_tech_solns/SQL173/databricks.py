# Databricks notebook source
# Use a fresh practice session. Only temporary views are created.
# Build incoming as a session-only example table.
spark.sql("""SELECT * FROM VALUES (1,'Ana',100,'2026-01-01'),(1,'Ana',120,'2026-01-02'),(2,'Ben',80,'2026-01-01'),(2,'Ben',80,'2026-01-01'),(7,'Gia',95,'2026-01-03') AS sample(id,name,salary,updated)""").createOrReplaceTempView("incoming")

# COMMAND ----------

# Remove identical copies and select the newest version per ID. Add a stable event key if different updates share a timestamp.
result = spark.sql("""
WITH r AS
  (SELECT *,
          ROW_NUMBER() OVER(PARTITION BY id
                            ORDER BY updated DESC) AS rn
   FROM
     (SELECT DISTINCT *
      FROM incoming))
SELECT id,
       name,
       salary,
       updated
FROM r
WHERE rn = 1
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
    "SQL173",
    result.columns,
    result.collect(),
    {
        "columns": ["id", "name", "salary", "updated"],
        "rows": [
            [1, "Ana", 120, "2026-01-02"],
            [2, "Ben", 80, "2026-01-01"],
            [7, "Gia", 95, "2026-01-03"],
        ],
    },
)
