# Databricks notebook source
# Use a fresh practice session. Only temporary views are created.
# Build sales as a session-only example table.
spark.sql("""SELECT * FROM VALUES (1,'A','P1','2026-01-01',100),(2,'A','P2','2026-01-02',50),(3,'A','P1','2026-01-05',30),(4,'B','P2','2026-01-02',70),(5,'B','P1','2026-02-01',90) AS sample(id,customer,product,day,amount)""").createOrReplaceTempView("sales")
# Build customers as a session-only example table.
spark.sql("""SELECT * FROM VALUES ('A','Dubai'),('B','Riyadh'),('C','Doha') AS sample(customer,city)""").createOrReplaceTempView("customers")

# COMMAND ----------

# Build a distinct product list before pairing every customer with every product.
result = spark.sql("""
SELECT c.customer,
       p.product
FROM customers c
CROSS JOIN
  (SELECT DISTINCT product
   FROM sales) p
ORDER BY 1,
         2;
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
    "SQL121",
    result.columns,
    result.collect(),
    {
        "columns": ["customer", "product"],
        "rows": [
            ["A", "P1"],
            ["A", "P2"],
            ["B", "P1"],
            ["B", "P2"],
            ["C", "P1"],
            ["C", "P2"],
        ],
    },
)
