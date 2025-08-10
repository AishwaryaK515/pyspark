"""
EXAMPLE 20: DENSE RANK
----------------------
This example demonstrates dense ranking.
- dense_rank() vs rank()
- Handles ties in ranking
- Shows customer ranking by spending
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window

spark = SparkSession.builder.appName("Example20").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")


df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")


result = df.limit(20)
result.show()

spark.stop()