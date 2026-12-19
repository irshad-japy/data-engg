"""Run one lesson and compare its rows to the original SQL exercise."""

import os

os.environ.setdefault("SPARK_LOCAL_IP", "127.0.0.1")
import sqlite3, json, sys, argparse, runpy
from pathlib import Path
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


def check(folder, engine, spark=None):
    folder = folder.resolve()

    def read(file):
        return (folder / file).read_text()

    expected = json.loads(read("expected.json"))
    db = sqlite3.connect(":memory:")
    db.executescript(read("setup.sql"))
    names = [
        r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")
    ]
    print(folder.name, flush=True)
    if engine in ("all", "sql"):
        for file in ["sql.sql", *sorted(folder.glob("alt*.sql"))]:
            cur = db.execute(read(file))
            validate(
                Path(file).name,
                [c[0] for c in cur.description],
                cur.fetchall(),
                expected,
            )
    if engine in ("all", "pandas"):
        import pandas as pd

        frames = {t: pd.read_sql_query(f"SELECT * FROM {t}", db) for t in names}
        answer = runpy.run_path(str(folder / "pandas_solution.py"))["solve"](**frames)
        validate(
            "pandas",
            answer.columns,
            answer.astype(object).where(answer.notna(), None).values.tolist(),
            expected,
        )
    if engine in ("all", "pyspark", "spark_sql"):
        if spark is None:
            from pyspark.sql import SparkSession

            spark = (
                SparkSession.builder.master("local[2]")
                .appName("SevenTech")
                .config("spark.sql.shuffle.partitions", "2")
                .config("spark.ui.enabled", "false")
                .getOrCreate()
            )
            spark.sparkContext.setLogLevel("ERROR")
        frames = {}
        for t in names:
            # Local views keep the sample data in memory without external files.
            values = next(
                line.split("VALUES ", 1)[1].rstrip(";")
                for line in read("setup.sql").splitlines()
                if line.startswith("INSERT INTO " + t + " ")
            )
            fields = ",".join(row[1] for row in db.execute(f"pragma table_info({t})"))
            frames[t] = spark.sql(f"SELECT * FROM VALUES {values} AS sample({fields})")
            frames[t].createOrReplaceTempView(t)
        if engine in ("all", "pyspark"):
            result = runpy.run_path(str(folder / "pyspark_solution.py"))["solve"](
                **frames
            )
            validate("pyspark", result.columns, result.collect(), expected)
        if engine in ("all", "spark_sql"):
            result = spark.sql(read("spark.sql"))
            validate("spark_sql", result.columns, result.collect(), expected)
    db.close()
    return spark


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "engine",
        nargs="?",
        default="all",
        choices=["sql", "pandas", "pyspark", "spark_sql", "all"],
    )
    session = check(Path(__file__).resolve().parent, parser.parse_args().engine)
    if session:
        session.stop()
