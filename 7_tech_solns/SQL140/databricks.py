# Databricks notebook source
# Use a fresh practice session. Only temporary views are created.
# Build sales as a session-only example table.
spark.sql("""SELECT * FROM VALUES (1,'A','P1','2026-01-01',100),(2,'A','P2','2026-01-02',50),(3,'A','P1','2026-01-05',30),(4,'B','P2','2026-01-02',70),(5,'B','P1','2026-02-01',90) AS sample(id,customer,product,day,amount)""").createOrReplaceTempView("sales")

# COMMAND ----------

# Give each product its own amount column. Insert zero for other products before summing by customer.
result = spark.sql("""
SELECT customer,
       SUM(CASE
               WHEN product = 'P1' THEN amount
               ELSE 0
           END) AS p1,
       SUM(CASE
               WHEN product = 'P2' THEN amount
               ELSE 0
           END) AS p2
FROM sales
GROUP BY customer
ORDER BY customer;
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
    "SQL140",
    result.columns,
    result.collect(),
    {"columns": ["customer", "p1", "p2"], "rows": [["A", 130, 50], ["B", 90, 70]]},
)
