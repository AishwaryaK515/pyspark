"""
EXAMPLE 19: LEAD AND LAG
------------------------
This example shows accessing previous/next rows.
- lag() gets previous row value
- lead() gets next row value
- Useful for comparing consecutive records
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window

spark = SparkSession.builder.appName("Example19").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")


df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")


result = df.limit(20)
result.show()

spark.stop()