"""
EXAMPLE 46: GEOGRAPHIC PERFORMANCE
----------------------------------
This example analyzes regional metrics.
- Regional performance indices
- Geographic comparisons
- Location-based analytics
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window

spark = SparkSession.builder.appName("Example46").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")


df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")


result = df.limit(20)
result.show()

spark.stop()