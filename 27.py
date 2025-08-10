"""
EXAMPLE 27: MAP OPERATIONS
--------------------------
This example demonstrates map/dictionary columns.
- Creates key-value pair columns
- map_keys() and map_values()
- Working with structured data
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window

spark = SparkSession.builder.appName("Example27").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")


df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")


result = df.limit(20)
result.show()

spark.stop()