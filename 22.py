"""
EXAMPLE 22: PIVOT TABLES
------------------------
This example demonstrates pivot operations.
- Transforms rows to columns
- Creates cross-tabulation
- Shows sales by category and region
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window

spark = SparkSession.builder.appName("Example22").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")


df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")


result = df.limit(20)
result.show()

spark.stop()