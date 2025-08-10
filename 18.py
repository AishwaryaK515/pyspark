"""
EXAMPLE 18: CROSS JOIN
----------------------
This example demonstrates cartesian product.
- Creates all possible combinations
- Useful for generating test data
- Shows product-store combinations
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window

spark = SparkSession.builder.appName("Example18").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")


df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")


result = df.limit(20)
result.show()

spark.stop()