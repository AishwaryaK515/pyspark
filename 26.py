"""
EXAMPLE 26: EXPLODE ARRAYS
--------------------------
This example shows flattening arrays.
- explode() converts array to rows
- One row per array element
- Useful for normalized data
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window

spark = SparkSession.builder.appName("Example26").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")


df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")


result = df.limit(20)
result.show()

spark.stop()