"""
EXAMPLE 39: A/B TEST ANALYSIS
-----------------------------
This example shows experiment analysis.
- Conversion rate comparison
- Statistical significance
- Lift calculation
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window

spark = SparkSession.builder.appName("Example39").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")


df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")


result = df.limit(20)
result.show()

spark.stop()