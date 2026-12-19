# Databricks notebook source
# Use a fresh practice session. Only temporary views are created.
# Build sales as a session-only example table.
spark.sql("""SELECT * FROM VALUES (1,'A','P1','2026-01-01',100),(2,'A','P2','2026-01-02',50),(3,'A','P1','2026-01-05',30),(4,'B','P2','2026-01-02',70),(5,'B','P1','2026-02-01',90) AS sample(id,customer,product,day,amount)""").createOrReplaceTempView("sales")

# COMMAND ----------

# Average this order and up to two earlier orders. Use available rows at the beginning.
result = spark.sql("""
SELECT customer,
       id,
       amount,
       ROUND(AVG(amount) OVER(PARTITION BY customer
                              ORDER BY day, id ROWS BETWEEN 2 PRECEDING AND CURRENT ROW), 2) AS moving_avg
FROM sales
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
    "SQL163",
    result.columns,
    result.collect(),
    {
        "columns": ["customer", "id", "amount", "moving_avg"],
        "rows": [
            ["A", 1, 100, 100.0],
            ["A", 2, 50, 75.0],
            ["A", 3, 30, 60.0],
            ["B", 4, 70, 70.0],
            ["B", 5, 90, 80.0],
        ],
    },
)
