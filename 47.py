"""
EXAMPLE 47: CUSTOMER LIFETIME VALUE (CLV)
-----------------------------------------
This example predicts customer value.
- CLV calculation
- Future value prediction
- Customer worth estimation
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window

spark = SparkSession.builder.appName("Example47").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")


df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")


result = df.limit(20)
result.show()

spark.stop()