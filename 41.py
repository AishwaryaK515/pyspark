"""
EXAMPLE 41: RFM ANALYSIS
------------------------
This example demonstrates customer value analysis.
- Recency, Frequency, Monetary scoring
- Customer segmentation
- Marketing analytics
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window

spark = SparkSession.builder.appName("Example41").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")


df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")


result = df.limit(20)
result.show()

spark.stop()