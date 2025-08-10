"""
EXAMPLE 1: BASIC FILTER
----------------------
This example demonstrates basic filtering operations in Spark.
- Filters transactions where price > 500
- Shows how to use filter() and select() operations
- Counts total matching records
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder.appName("Example1_BasicFilter").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")


df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")
print(f"Loaded {df.count()} records from transactions.csv")


result = df.filter(col("price") > 500).select("product_id", "price").limit(10)
result.show()

total = df.filter(col("price") > 500).count()
print(f"Total products with price > 500: {total}")

spark.stop()