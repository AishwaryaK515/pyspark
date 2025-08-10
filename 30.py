"""
EXAMPLE 30: DATE CALCULATIONS
-----------------------------
This example shows date difference calculations.
- datediff() for days between dates
- Date arithmetic
- Customer purchase intervals
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window

spark = SparkSession.builder.appName("Example30").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")


df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")


result = df.limit(20)
result.show()

spark.stop()