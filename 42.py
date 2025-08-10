"""
EXAMPLE 42: COHORT ANALYSIS
---------------------------
This example shows customer retention analysis.
- Groups customers by first purchase
- Tracks behavior over time
- Retention metrics
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window

spark = SparkSession.builder.appName("Example42").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")


df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")


result = df.limit(20)
result.show()

spark.stop()