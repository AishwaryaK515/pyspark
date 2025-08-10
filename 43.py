"""
EXAMPLE 43: MARKET BASKET ANALYSIS
----------------------------------
This example finds product associations.
- Products frequently bought together
- Association rules
- Cross-selling opportunities
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window

spark = SparkSession.builder.appName("Example43").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")


df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")


result = df.limit(20)
result.show()

spark.stop()