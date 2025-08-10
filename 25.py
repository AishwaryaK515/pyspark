"""
EXAMPLE 25: ARRAY OPERATIONS
----------------------------
This example demonstrates array functions.
- collect_list() and collect_set()
- Array size and element access
- Working with list columns
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window

spark = SparkSession.builder.appName("Example25").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")


df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")


result = df.limit(20)
result.show()

spark.stop()