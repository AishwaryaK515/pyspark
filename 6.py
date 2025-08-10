"""
EXAMPLE 6: GROUP BY MULTIPLE COLUMNS
------------------------------------
This example shows grouping by multiple columns with statistics.
- Groups by category AND region
- Calculates count, avg, min, max for each group
- Demonstrates multi-level aggregation
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *

spark = SparkSession.builder.appName("Example6_GroupByMultiple").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")

df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")


result = df.groupBy("category", "region").agg(
    count("*").alias("count"),
    round(avg("price"), 2).alias("avg_price"),
    round(min("price"), 2).alias("min_price"),
    round(max("price"), 2).alias("max_price")
).orderBy("category", "region")

result.show(30)
spark.stop()