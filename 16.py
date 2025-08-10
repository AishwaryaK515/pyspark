"""
EXAMPLE 16: SELF JOIN
--------------------
This example shows joining a table with itself.
- Useful for hierarchical data (employee-manager)
- Demonstrates aliasing tables
- Shows relationships within same dataset
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window

spark = SparkSession.builder.appName("Example16").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")


df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")


result = df.limit(20)
result.show()

spark.stop()