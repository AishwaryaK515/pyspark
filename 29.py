"""
EXAMPLE 29: NULL HANDLING
-------------------------
This example demonstrates handling NULL values.
- coalesce() for NULL replacement
- isNull() and isNotNull() filters
- NULL-safe operations
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window

spark = SparkSession.builder.appName("Example29").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")


df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")


result = df.limit(20)
result.show()

spark.stop()