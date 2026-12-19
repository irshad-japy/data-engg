"""Usage: uv run 7_tech_solns/practice.py 131 all"""
import argparse
from pathlib import Path
import runpy

root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument("lesson", choices=["all", *map(str, range(101,176))])
parser.add_argument("engine", nargs="?", default="all",
                    choices=["all","sql","pandas","pyspark","spark_sql"])
args = parser.parse_args()
folders = sorted(root.glob("SQL???")) if args.lesson=="all" else [root / ("SQL"+args.lesson)]
session = None
try:
    for folder in folders:
        check = runpy.run_path(str(folder / "run.py"))["check"]
        session = check(folder, args.engine, session)
finally:
    if session is not None:
        session.stop()
print(f"{len(folders)} lessons passed for {args.engine}")
