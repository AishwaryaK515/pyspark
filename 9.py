"""
EXAMPLE 9: CONDITIONAL CATEGORIZATION
-------------------------------------
This example demonstrates conditional column creation.
- Uses when() for if-then-else logic
- Creates price segments (Budget/Standard/Premium/Luxury)
- Groups by the new categories
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *

spark = SparkSession.builder.appName("Example9_ConditionalColumns").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")

df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")


result = df.withColumn(
    "price_segment",
    when(col("price") < 100, "Budget")
    .when(col("price") < 300, "Standard")
    .when(col("price") < 600, "Premium")
    .otherwise("Luxury")
).groupBy("price_segment").agg(
    count("*").alias("count"),
    round(avg("price"), 2).alias("avg_price")
).orderBy("avg_price")

result.show()
spark.stop()