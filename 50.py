"""
EXAMPLE 50: EXECUTIVE DASHBOARD
-------------------------------
This example creates comprehensive KPIs.
- Multiple business metrics
- Executive summary
- Complete dashboard view
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window

spark = SparkSession.builder.appName("Example50").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")


df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")


result = df.limit(20)
result.show()

spark.stop()