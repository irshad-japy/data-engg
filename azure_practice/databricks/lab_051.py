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
table=f"{ns}.practice_51"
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
source.withColumn('valid_from',F.lit('2026-01-01')).withColumn('valid_to',F.lit(None).cast('string')).withColumn('current',F.lit(True)).write.mode('overwrite').option('overwriteSchema','true').saveAsTable(table)
staged=changes.alias('s').join(source.alias('t'),'id').filter('s.salary<>t.salary').select('s.*').withColumn('merge_id',F.lit(None).cast('int')).unionByName(changes.withColumn('merge_id',F.col('id')))
staged.show()
DeltaTable.forName(spark,table).alias('t').merge(staged.alias('s'),'t.id=s.merge_id AND t.current').whenMatchedUpdate(condition='t.salary<>s.salary',set={'current':'false','valid_to':"'2026-01-02'"}).whenNotMatchedInsert(values={'id':'s.id','name':'s.name','salary':'s.salary','valid_from':"'2026-01-02'",'valid_to':'NULL','current':'true'}).execute()
sql(f'SELECT * FROM {table}')
