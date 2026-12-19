# Databricks notebook source
# Use a fresh practice session. Only temporary views are created.
# Build sales as a session-only example table.
spark.sql("""SELECT * FROM VALUES (1,'A','P1','2026-01-01',100),(2,'A','P2','2026-01-02',50),(3,'A','P1','2026-01-05',30),(4,'B','P2','2026-01-02',70),(5,'B','P1','2026-02-01',90) AS sample(id,customer,product,day,amount)""").createOrReplaceTempView("sales")

# COMMAND ----------

# Divide the change by the previous amount. Skip zero denominators and round the percentage.
result = spark.sql("""
WITH r AS
  (SELECT *,
          LAG(amount) OVER(PARTITION BY customer
                           ORDER BY day, id) AS prev
   FROM sales)
SELECT customer,
       id,
       ROUND(100.0 * (amount - prev) / NULLIF(prev, 0), 2) AS pct
FROM r
ORDER BY customer,
         day,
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
    "SQL161",
    result.columns,
    result.collect(),
    {
        "columns": ["customer", "id", "pct"],
        "rows": [
            ["A", 1, None],
            ["A", 2, -50.0],
            ["A", 3, -40.0],
            ["B", 4, None],
            ["B", 5, 28.57],
        ],
    },
)
