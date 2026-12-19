# Databricks notebook source
# Use a fresh practice session. Only temporary views are created.
# Build sales as a session-only example table.
spark.sql("""SELECT * FROM VALUES (1,'A','P1','2026-01-01',100),(2,'A','P2','2026-01-02',50),(3,'A','P1','2026-01-05',30),(4,'B','P2','2026-01-02',70),(5,'B','P1','2026-02-01',90) AS sample(id,customer,product,day,amount)""").createOrReplaceTempView("sales")

# COMMAND ----------

# Each customer and product pair gets a separate subtotal.
result = spark.sql("""
SELECT customer,
       product,
       SUM(amount) AS total
FROM sales
GROUP BY customer,
         product
ORDER BY customer,
         product;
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
    "SQL115",
    result.columns,
    result.collect(),
    {
        "columns": ["customer", "product", "total"],
        "rows": [
            ["A", "P1", 130],
            ["A", "P2", 50],
            ["B", "P1", 90],
            ["B", "P2", 70],
        ],
    },
)
