"""
EXAMPLE 10: TOP N QUERIES
-------------------------
This example shows how to get top N records.
- Orders by price descending
- Limits to top 10 results
- Demonstrates orderBy() and limit()
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *

spark = SparkSession.builder.appName("Example10_TopN").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")

df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")


result = df.orderBy(desc("price")).select(
    "transaction_id", "customer_id", "product_id", "category", "price"
).limit(10)

result.show()
spark.stop()