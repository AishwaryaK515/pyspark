"""
EXAMPLE 13: WINDOW FUNCTIONS - RANKING
--------------------------------------
This example demonstrates window functions for ranking.
- Uses rank() to rank products within each category
- Partitions data by category
- Shows top 3 products per category by price
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window

spark = SparkSession.builder.appName("Example13_WindowRank").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")

df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")


window_spec = Window.partitionBy("category").orderBy(desc("price"))
result = df.withColumn(
    "rank", rank().over(window_spec)
).filter(col("rank") <= 3).select(
    "category", "product_id", "price", "rank"
).orderBy("category", "rank")

result.show(30)
spark.stop()