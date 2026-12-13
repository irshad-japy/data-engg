from pathlib import Path
from pyspark.sql import SparkSession
from delta import configure_spark_with_delta_pip
from delta.tables import DeltaTable
root=Path(__file__).resolve().parents[1]/'reports'/'local_delta'
builder=(SparkSession.builder.master('local[2]').appName('delta-lab').config('spark.sql.extensions','io.delta.sql.DeltaSparkSessionExtension').config('spark.sql.catalog.spark_catalog','org.apache.spark.sql.delta.catalog.DeltaCatalog').config('spark.sql.shuffle.partitions','4'))
spark=configure_spark_with_delta_pip(builder).getOrCreate()
source=spark.createDataFrame([(1,'Ana',100),(2,'Ben',80),(3,'Cara',70)],'id int,name string,salary int')
changes=spark.createDataFrame([(1,'Ana',120),(4,'Dev',90)],source.schema)
source.show();changes.show();source.write.format('delta').mode('overwrite').save(str(root))
t=DeltaTable.forPath(spark,str(root));version=t.history(1).first()['version']
t.alias('t').merge(changes.alias('s'),'t.id=s.id').whenMatchedUpdateAll().whenNotMatchedInsertAll().execute()
t.toDF().orderBy('id').show();assert t.toDF().count()==4
spark.read.format('delta').option('versionAsOf',version).load(str(root)).show();t.history().show(truncate=False)
spark.stop()
