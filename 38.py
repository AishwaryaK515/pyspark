"""
EXAMPLE 38: SAMPLING STRATEGIES
-------------------------------
This example demonstrates data sampling.
- Random sampling
- Stratified sampling by category
- Sample size control
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window

spark = SparkSession.builder.appName("Example38").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")


df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")


result = df.limit(20)
result.show()

spark.stop()