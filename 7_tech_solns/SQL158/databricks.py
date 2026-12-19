# Databricks notebook source
# Use a fresh practice session. Only temporary views are created.
# Build sales as a session-only example table.
spark.sql("""SELECT * FROM VALUES (1,'A','P1','2026-01-01',100),(2,'A','P2','2026-01-02',50),(3,'A','P1','2026-01-05',30),(4,'B','P2','2026-01-02',70),(5,'B','P1','2026-02-01',90) AS sample(id,customer,product,day,amount)""").createOrReplaceTempView("sales")

# COMMAND ----------

# Look one order back within this customer. The first row has no previous amount.
result = spark.sql("""
SELECT customer,
       id,
       amount,
       LAG(amount) OVER(PARTITION BY customer
                        ORDER BY day, id) AS previous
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
    "SQL158",
    result.columns,
    result.collect(),
    {
        "columns": ["customer", "id", "amount", "previous"],
        "rows": [
            ["A", 1, 100, None],
            ["A", 2, 50, 100],
            ["A", 3, 30, 50],
            ["B", 4, 70, None],
            ["B", 5, 90, 70],
        ],
    },
)
