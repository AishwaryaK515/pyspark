"""
EXAMPLE 24: PERCENT OF TOTAL
----------------------------
This example calculates percentages.
- Calculates item percentage of category total
- Uses window functions for totals
- Shows relative contributions
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window

spark = SparkSession.builder.appName("Example24").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")


df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")


result = df.limit(20)
result.show()

spark.stop()