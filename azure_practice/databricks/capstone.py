# Databricks notebook source
from pyspark.sql import functions as F
import re
dbutils.widgets.text('schema','');dbutils.widgets.text('source_path','')
ns=dbutils.widgets.get('schema');path=dbutils.widgets.get('source_path')
assert re.fullmatch(r'[A-Za-z_][A-Za-z0-9_]*\.[A-Za-z_][A-Za-z0-9_]*',ns)
assert path.startswith('abfss://')
bronze=spark.read.option('header',True).csv(path);bronze.show()
silver=bronze.withColumn('amount',F.col('amount').cast('int')).filter('amount is not null').dropDuplicates(['order_id']);silver.show()
gold=silver.groupBy('product').sum('amount');gold.show()
for name,df in [('bronze',bronze),('silver',silver),('gold',gold)]:df.write.format('delta').mode('overwrite').saveAsTable(f'{ns}.practice_capstone_{name}')
assert gold.agg(F.sum('sum(amount)')).first()[0]==340, 'Expected full fixture only'
