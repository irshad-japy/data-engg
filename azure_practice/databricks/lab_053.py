# Databricks notebook source
# Run on Databricks compute with Unity Catalog privileges.
dbutils.widgets.text("schema", "")
ns=dbutils.widgets.get("schema")
import re
assert re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*\.[A-Za-z_][A-Za-z0-9_]*",ns), "Set schema widget to catalog.schema"
from pyspark.sql import functions as F, Window as W
from delta.tables import DeltaTable
spark.sql(f"USE {ns}")
source=spark.createDataFrame([(1,"Ana",100),(2,"Ben",80),(3,"Cara",70)],"id int,name string,salary int")
changes=spark.createDataFrame([(1,"Ana",120),(4,"Dev",90)],source.schema)
table=f"{ns}.practice_53"
assert table.split('.')[-1].startswith('practice_')
# Reset only the dedicated lab table, never use a production schema.
source.write.format("delta").mode("overwrite").option("overwriteSchema","true").saveAsTable(table)
source.show()
changes.show()
def sql(query):
    result=spark.sql(query)
    result.show(truncate=False)
    return result

# COMMAND ----------
v=DeltaTable.forName(spark,table).history(1).first()['version']
sql(f'DELETE FROM {table} WHERE id=1')
sql(f'RESTORE TABLE {table} TO VERSION AS OF {v}')
sql(f'SELECT * FROM {table}')
