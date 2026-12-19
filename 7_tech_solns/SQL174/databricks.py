# Databricks notebook source
# Use a fresh practice session. Only temporary views are created.
# Build sales as a session-only example table.
spark.sql("""SELECT * FROM VALUES (1,'A','P1','2026-01-01',100),(2,'A','P2','2026-01-02',50),(3,'A','P1','2026-01-05',30),(4,'B','P2','2026-01-02',70),(5,'B','P1','2026-02-01',90) AS sample(id,customer,product,day,amount)""").createOrReplaceTempView("sales")

# COMMAND ----------

# Start a session at the first order or after a gap greater than two days. Count starts separately per customer.
result = spark.sql("""
WITH gaps AS
  (SELECT *,
          LAG(day) OVER(PARTITION BY customer
                        ORDER BY day, id) AS prev
   FROM sales),
     flags AS
  (SELECT *,
          CASE
              WHEN prev IS NULL
                   OR datediff(day, prev) > 2 THEN 1
              ELSE 0
          END AS new_session
   FROM gaps)
SELECT customer,
       id,
       day,
       SUM(new_session) OVER(PARTITION BY customer
                             ORDER BY day, id ROWS UNBOUNDED PRECEDING) AS session_id
FROM flags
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
    "SQL174",
    result.columns,
    result.collect(),
    {
        "columns": ["customer", "id", "day", "session_id"],
        "rows": [
            ["A", 1, "2026-01-01", 1],
            ["A", 2, "2026-01-02", 1],
            ["A", 3, "2026-01-05", 2],
            ["B", 4, "2026-01-02", 1],
            ["B", 5, "2026-02-01", 2],
        ],
    },
)
