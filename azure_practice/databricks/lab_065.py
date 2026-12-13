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
table=f"{ns}.practice_65"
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
dbutils.widgets.text('volume','')
volume=dbutils.widgets.get('volume').rstrip('/')
assert volume.startswith('/Volumes/'), 'Create a UC volume and set volume widget'
landing=f'{volume}/lab_65/incoming'
checkpoint=f'{volume}/lab_65/checkpoint'
schema_path=f'{volume}/lab_65/schema'
dbutils.fs.mkdirs(landing)
# Seed once. Do not overwrite ingested files.
if not any(x.name=='batch1.json' for x in dbutils.fs.ls(landing)):
    dbutils.fs.put(f'{landing}/batch1.json','{"id":1,"name":"Ana","salary":100}\n{"id":2,"name":"Ben","salary":80}\n{"id":3,"name":"Cara","salary":70}\n')
reader=(spark.readStream.format('cloudFiles').option('cloudFiles.format','json').option('cloudFiles.schemaLocation',schema_path).option('cloudFiles.schemaEvolutionMode','addNewColumns').load(landing))
stream=reader.withColumn('salary',F.col('salary').cast('int')).filter('salary>=80')
q=stream.writeStream.option('checkpointLocation',checkpoint).trigger(availableNow=True).toTable(table+'_stream')
q.awaitTermination()
sql(f'SELECT * FROM {table}_stream')
