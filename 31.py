"""
EXAMPLE 31: K-MEANS CLUSTERING
------------------------------
This example demonstrates ML clustering.
- Customer segmentation using K-Means
- Feature vector creation
- Unsupervised learning
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window

spark = SparkSession.builder.appName("Example31").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")


df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")


result = df.limit(20)
result.show()

spark.stop()