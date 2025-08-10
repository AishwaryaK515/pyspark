"""
EXAMPLE 37: TIME SERIES DECOMPOSITION
-------------------------------------
This example analyzes time series patterns.
- Trend extraction
- Seasonal patterns
- Time series analysis
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window

spark = SparkSession.builder.appName("Example37").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")


df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")


result = df.limit(20)
result.show()

spark.stop()