# Databricks notebook source
# Use a fresh practice session. Only temporary views are created.
# Build sales as a session-only example table.
spark.sql("""SELECT * FROM VALUES (1,'A','P1','2026-01-01',100),(2,'A','P2','2026-01-02',50),(3,'A','P1','2026-01-05',30),(4,'B','P2','2026-01-02',70),(5,'B','P1','2026-02-01',90) AS sample(id,customer,product,day,amount)""").createOrReplaceTempView("sales")

# COMMAND ----------

# Subtract January 1 from each sale date. The starting day has offset zero.
result = spark.sql("""
SELECT id,
       datediff(day, '2026-01-01') AS days
FROM sales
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
    "SQL138",
    result.columns,
    result.collect(),
    {"columns": ["id", "days"], "rows": [[1, 0], [2, 1], [3, 4], [4, 1], [5, 31]]},
)
