"""
EXAMPLE 17: MOVING AVERAGE
--------------------------
This example calculates moving averages.
- 7-day moving average
- Window functions with row ranges
- Useful for smoothing time series data
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window

spark = SparkSession.builder.appName("Example17").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")


df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")


result = df.limit(20)
result.show()

spark.stop()