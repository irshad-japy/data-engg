from pathlib import Path
from pyspark.sql import SparkSession, functions as F, Window as W
import argparse
parser=argparse.ArgumentParser();parser.add_argument('problem',type=int,choices=range(1,46));parser.add_argument('--n',type=int,default=3);args=parser.parse_args()
root=Path(__file__).resolve().parents[1];data=root/'data';work=root/'reports'/f'work_{args.problem:02d}';work.mkdir(parents=True,exist_ok=True)
spark=SparkSession.builder.master('local[2]').appName('practice').config('spark.sql.shuffle.partitions','4').getOrCreate()
e=spark.read.option('header',True).schema('id int,name string,dept string,salary int,updated string').csv(str(data/'employees.csv'))
t=spark.read.option('header',True).schema(e.schema).csv(str(data/'target.csv'))
s=spark.read.option('header',True).schema('order_id int,customer string,product string,country string,day date,amount int,delivered date').csv(str(data/'sales.csv'))
d=spark.read.option('header',True).csv(str(data/'departments.csv'))
nested=spark.read.json(str(data/'nested.json'))
ew=W.partitionBy('id').orderBy(F.desc('updated'),F.desc_nulls_last('salary'),F.asc('name'))
latest=e.withColumn('rn',F.row_number().over(ew)).filter('rn=1').drop('rn');clean=latest.filter('salary is not null')
sw=W.partitionBy('customer').orderBy('day','order_id')
def show(label,df):
 print(label, 'rows=',df.count());df.show(30,truncate=False)

if args.problem==1:
 show("INPUT",e)
 a=e.distinct()
 show("STAGE A",a)
 b=a.dropDuplicates(['id'])
 show("FINAL",b)
 b.explain()

if args.problem==2:
 show("INPUT",clean)
 a=clean.withColumn('rank',F.dense_rank().over(W.orderBy(F.desc('salary'))))
 show("STAGE A",a)
 b=a.filter('rank=2')
 show("FINAL",b)
 b.explain()

if args.problem==3:
 show("INPUT",clean)
 a=clean.withColumn('rank',F.dense_rank().over(W.orderBy(F.desc('salary'))))
 show("STAGE A",a)
 b=a.filter(F.col('rank')==args.n)
 show("FINAL",b)
 b.explain()

if args.problem==4:
 show("INPUT",clean)
 a=clean.groupBy('dept').agg(F.max('salary').alias('max_salary'))
 show("STAGE A",a)
 b=a
 show("FINAL",b)
 b.explain()

if args.problem==5:
 show("INPUT",clean)
 a=clean.withColumn('rank',F.dense_rank().over(W.partitionBy('dept').orderBy(F.desc('salary'))))
 show("STAGE A",a)
 b=a.filter('rank<=3')
 show("FINAL",b)
 b.explain()

if args.problem==6:
 show("INPUT",clean)
 a=clean.withColumn('avg_salary',F.avg('salary').over(W.partitionBy('dept')))
 show("STAGE A",a)
 b=a.filter('salary>avg_salary')
 show("FINAL",b)
 b.explain()

if args.problem==7:
 show("INPUT",s)
 a=s.withColumn('running',F.sum('amount').over(sw.rowsBetween(W.unboundedPreceding,W.currentRow)))
 show("STAGE A",a)
 b=a
 show("FINAL",b)
 b.explain()

if args.problem==8:
 show("INPUT",s)
 a=s.withColumn('epoch_day',F.datediff('day',F.lit('1970-01-01')))
 show("STAGE A",a)
 b=a.withColumn('rolling',F.avg('amount').over(W.partitionBy('customer').orderBy('epoch_day').rangeBetween(-6,0)))
 show("FINAL",b)
 b.explain()

if args.problem==9:
 show("INPUT",e)
 a=e.groupBy('id').count()
 show("STAGE A",a)
 b=a.filter('count>1')
 show("FINAL",b)
 b.explain()

if args.problem==10:
 show("INPUT",e)
 a=e.withColumn('rn',F.row_number().over(ew))
 show("STAGE A",a)
 b=a.filter('rn=1').drop('rn')
 show("FINAL",b)
 b.explain()

if args.problem==11:
 show("INPUT",s)
 a=s.groupBy('customer').agg(F.min('day').alias('first'),F.max('day').alias('last'))
 show("STAGE A",a)
 b=a
 show("FINAL",b)
 b.explain()

if args.problem==12:
 show("INPUT",s)
 a=s.withColumn('previous',F.lag('amount').over(sw))
 show("STAGE A",a)
 b=a
 show("FINAL",b)
 b.explain()

if args.problem==13:
 show("INPUT",s)
 a=s.withColumn('next',F.lead('amount').over(sw))
 show("STAGE A",a)
 b=a
 show("FINAL",b)
 b.explain()

if args.problem==14:
 show("INPUT",s)
 a=s.withColumn('previous',F.lag('amount').over(sw))
 show("STAGE A",a)
 b=a.withColumn('difference',F.col('amount')-F.col('previous'))
 show("FINAL",b)
 b.explain()

if args.problem==15:
 show("INPUT",s)
 a=s.withColumn('month',F.date_format('day','MMM'))
 show("STAGE A",a)
 b=a.groupBy('customer').pivot('month',['Jan','Feb']).sum('amount')
 show("FINAL",b)
 b.explain()

if args.problem==16:
 show("INPUT",s)
 a=s.withColumn('month',F.date_format('day','MMM')).groupBy('customer').pivot('month',['Jan','Feb']).sum('amount')
 show("STAGE A",a)
 b=a.selectExpr('customer',"stack(2, 'Jan', Jan, 'Feb', Feb) as (month, amount)").filter('amount is not null')
 show("FINAL",b)
 b.explain()

if args.problem==17:
 show("INPUT",nested)
 a=nested.select('id','address.city','products')
 show("STAGE A",a)
 b=a
 show("FINAL",b)
 b.explain()

if args.problem==18:
 show("INPUT",nested)
 a=nested.select('id',F.explode('products').alias('product'))
 show("STAGE A",a)
 b=a
 show("FINAL",b)
 b.explain()

if args.problem==19:
 show("INPUT",e)
 a=spark.read.option('header',True).schema(e.schema).csv([str(data/'employees.csv'),str(data/'target.csv')])
 show("STAGE A",a)
 b=a
 show("FINAL",b)
 b.explain()

if args.problem==20:
 show("INPUT",s)
 s.write.mode('overwrite').partitionBy('country').parquet(str(work/'partitioned'))
 a=spark.read.parquet(str(work/'partitioned'))
 show("STAGE A",a)
 b=a.filter("country='US'")
 show("FINAL",b)
 b.explain()

if args.problem==21:
 show("INPUT",e)
 a=e.fillna({'salary':0})
 show("STAGE A",a)
 b=a.filter('salary>=0')
 show("FINAL",b)
 b.explain()

if args.problem==22:
 show("INPUT",s)
 a=s.withColumn('country',F.when(F.col('country').isin('US','USA','United States'),'US').otherwise(F.col('country')))
 show("STAGE A",a)
 b=a
 show("FINAL",b)
 b.explain()

if args.problem==23:
 show("INPUT",clean)
 a=clean.withColumn('band',F.when(F.col('salary')>=100,'High').otherwise('Standard'))
 show("STAGE A",a)
 b=a
 show("FINAL",b)
 b.explain()

if args.problem==24:
 show("INPUT",s)
 a=s.withColumn('date_string',F.date_format('day','dd-MM-yyyy'))
 show("STAGE A",a)
 b=a.withColumn('parsed',F.to_date('date_string','dd-MM-yyyy'))
 show("FINAL",b)
 b.explain()

if args.problem==25:
 show("INPUT",s)
 a=s.withColumn('days',F.datediff('delivered','day'))
 show("STAGE A",a)
 b=a
 show("FINAL",b)
 b.explain()

if args.problem==26:
 show("INPUT",s)
 a=s.withColumn('as_of',F.lit('2026-02-01').cast('date'))
 show("STAGE A",a)
 b=a.filter(F.col('day').between(F.date_sub('as_of',29),F.col('as_of')))
 show("FINAL",b)
 b.explain()

if args.problem==27:
 show("INPUT",e)
 show('INNER',e.join(d,'dept','inner'))
 show('RIGHT',e.join(d,'dept','right'))
 a=e.join(d,'dept','left')
 show("STAGE A",a)
 b=e.join(d,'dept','full')
 show("FINAL",b)
 b.explain()

if args.problem==28:
 show("INPUT",e)
 a=e.join(F.broadcast(d),'dept')
 show("STAGE A",a)
 b=a
 show("FINAL",b)
 b.explain()

if args.problem==29:
 show("INPUT",e)
 a=e.withColumn('salt',F.pmod(F.col('id'),F.lit(3)))
 show("STAGE A",a)
 b=a.join(d.withColumn('salt',F.explode(F.array(*[F.lit(i) for i in range(3)]))),['dept','salt'])
 show("FINAL",b)
 b.explain()

if args.problem==30:
 show("INPUT",latest)
 a=latest.join(t,'id','left_anti')
 show("STAGE A",a)
 b=a
 show("FINAL",b)
 b.explain()

if args.problem==31:
 show("INPUT",latest)
 a=latest.join(t,'id','left_semi')
 show("STAGE A",a)
 b=a
 show("FINAL",b)
 b.explain()

if args.problem==32:
 show("INPUT",latest)
 a=latest.alias('s').join(t.alias('t'),F.col('s.id')==F.col('t.id'),'full')
 show("STAGE A",a)
 b=a.select(F.coalesce('s.id','t.id').alias('id'),F.when(F.col('t.id').isNull(),'insert').when(F.col('s.id').isNull(),'delete').when(~F.col('s.salary').eqNullSafe(F.col('t.salary')),'update').otherwise('unchanged').alias('status'))
 show("FINAL",b)
 b.explain()

if args.problem==33:
 show("INPUT",e)
 a=e.filter(F.col('updated')>F.lit('2026-01-01'))
 show("STAGE A",a)
 b=a
 show("FINAL",b)
 b.explain()

if args.problem==34:
 show("INPUT",latest)
 a=latest.unionByName(t.join(latest,'id','left_anti'))
 show("STAGE A",a)
 b=a
 show("FINAL",b)
 b.explain()

if args.problem==35:
 show("INPUT",latest)
 a=t.join(latest.select('id','salary').alias('n'),'id','left').select(t['*'],F.when(F.col('n.salary').isNotNull() & ~t.salary.eqNullSafe(F.col('n.salary')),F.lit('2026-01-02')).alias('end_date'))
 show("STAGE A",a)
 b=a.withColumn('current',F.col('end_date').isNull()).unionByName(latest.alias('s').join(t.alias('t'),(F.col('s.id')==F.col('t.id')) & F.col('s.salary').eqNullSafe(F.col('t.salary')),'left_anti').withColumn('end_date',F.lit(None).cast('string')).withColumn('current',F.lit(True)))
 show("FINAL",b)
 b.explain()

if args.problem==36:
 show("INPUT",latest)
 a=latest.withColumn('surrogate',F.sha2(F.col('id').cast('string'),256))
 show("STAGE A",a)
 b=a
 show("FINAL",b)
 b.explain()

if args.problem==37:
 show("INPUT",nested)
 a=spark.createDataFrame([('spark azure spark',),('azure data',)],['line']).select(F.explode(F.split('line',' ')).alias('word'))
 show("STAGE A",a)
 b=a.groupBy('word').count()
 show("FINAL",b)
 b.explain()

if args.problem==38:
 show("INPUT",s)
 a=s.withColumn('month',F.date_format('day','yyyy-MM'))
 show("STAGE A",a)
 b=a.groupBy('country','product','month').sum('amount')
 show("FINAL",b)
 b.explain()

if args.problem==39:
 show("INPUT",s)
 a=s.groupBy('product').sum('amount').withColumnRenamed('sum(amount)','total')
 show("STAGE A",a)
 b=a.withColumn('percent',100*F.col('total')/F.sum('total').over(W.partitionBy()))
 show("FINAL",b)
 b.explain()

if args.problem==40:
 show("INPUT",s)
 a=s.repartition(4,'customer')
 show("STAGE A",a)
 b=a.coalesce(2)
 print('Partitions',a.rdd.getNumPartitions(),b.rdd.getNumPartitions())
 show("FINAL",b)
 b.explain()

if args.problem==41:
 show("INPUT",s)
 a=s.filter('amount>=50').select('product','amount')
 show("STAGE A",a)
 b=a.groupBy('product').sum('amount')
 show("FINAL",b)
 b.explain()

if args.problem==42:
 show("INPUT",s)
 a=s.filter('amount>=50').cache()
 show("STAGE A",a)
 a.count()
 b=a.groupBy('customer').sum('amount')
 show("FINAL",b)
 b.explain()

if args.problem==43:
 show("INPUT",s)
 spark.range(10000).selectExpr('id','id % 10 as bucket').write.mode('overwrite').parquet(str(work/'large_sample'))
 a=spark.read.parquet(str(work/'large_sample')).select('bucket')
 show("STAGE A",a)
 b=a.groupBy('bucket').count()
 show("FINAL",b)
 b.explain()

if args.problem==44:
 show("INPUT",nested)
 a=spark.read.schema('id long, _corrupt_record string').json(str(data/'bad.json')).cache()
 show("STAGE A",a)
 a.count()
 b=a.filter('_corrupt_record is not null')
 show("FINAL",b)
 b.explain()

if args.problem==45:
 show("INPUT",s)
 a=s.withColumn('year',F.year('day')).withColumn('month',F.month('day')).withColumn('date',F.dayofmonth('day'))
 show("STAGE A",a)
 a.repartition('year','month','date').write.mode('overwrite').partitionBy('year','month','date').parquet(str(work/'output'))
 b=spark.read.parquet(str(work/'output'))
 show("FINAL",b)
 b.explain()

spark.catalog.clearCache();spark.stop()
