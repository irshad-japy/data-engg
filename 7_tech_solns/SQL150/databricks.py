# Databricks notebook source
# Use a fresh practice session. Only temporary views are created.
# Build sales as a session-only example table.
spark.sql("""SELECT * FROM VALUES (1,'A','P1','2026-01-01',100),(2,'A','P2','2026-01-02',50),(3,'A','P1','2026-01-05',30),(4,'B','P2','2026-01-02',70),(5,'B','P1','2026-02-01',90) AS sample(id,customer,product,day,amount)""").createOrReplaceTempView("sales")

# COMMAND ----------

# Compare raw revenue with the sum of customer totals. A nonzero difference signals a mismatch.
result = spark.sql("""
WITH totals AS
  (SELECT customer,
          SUM(amount) AS total
   FROM sales
   GROUP BY customer)
SELECT
  (SELECT SUM(amount)
   FROM sales) AS source_total,
       SUM(total) AS grouped_total,

  (SELECT SUM(amount)
   FROM sales) - SUM(total) AS difference
FROM totals;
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
    "SQL150",
    result.columns,
    result.collect(),
    {
        "columns": ["source_total", "grouped_total", "difference"],
        "rows": [[340, 340, 0]],
    },
)
