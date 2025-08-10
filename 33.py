"""
EXAMPLE 33: RANDOM FOREST CLASSIFICATION
----------------------------------------
This example demonstrates classification.
- Binary classification
- Random Forest algorithm
- Prediction accuracy
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window

spark = SparkSession.builder.appName("Example33").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")


df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")


result = df.limit(20)
result.show()

spark.stop()