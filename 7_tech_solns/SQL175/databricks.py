# Databricks notebook source
# Use a fresh practice session. Only temporary views are created.
# Build sales as a session-only example table.
spark.sql("""SELECT * FROM VALUES (1,'A','P1','2026-01-01',100),(2,'A','P2','2026-01-02',50),(3,'A','P1','2026-01-05',30),(4,'B','P2','2026-01-02',70),(5,'B','P1','2026-02-01',90) AS sample(id,customer,product,day,amount)""").createOrReplaceTempView("sales")

# COMMAND ----------

# Collapse repeated dates first. Within each streak the date minus its sequence number stays constant. Summarize each streak.
result = spark.sql("""
WITH days AS
  (SELECT DISTINCT customer,
                   day
   FROM sales),
     r AS
  (SELECT *,
          datediff(day, '1970-01-01') - ROW_NUMBER() OVER(PARTITION BY customer
                                                          ORDER BY day) AS island
   FROM days)
SELECT customer,
       MIN(day) AS start_day,
       MAX(day) AS end_day,
       COUNT(*) AS days
FROM r
GROUP BY customer,
         island
ORDER BY customer,
         start_day;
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
    "SQL175",
    result.columns,
    result.collect(),
    {
        "columns": ["customer", "start_day", "end_day", "days"],
        "rows": [
            ["A", "2026-01-01", "2026-01-02", 2],
            ["A", "2026-01-05", "2026-01-05", 1],
            ["B", "2026-01-02", "2026-01-02", 1],
            ["B", "2026-02-01", "2026-02-01", 1],
        ],
    },
)
