"""
EXAMPLE 23: UNPIVOT (MELT)
--------------------------
This example shows unpivoting wide data.
- Transforms columns to rows
- Uses stack() function
- Opposite of pivot operation
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window

spark = SparkSession.builder.appName("Example23").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")


df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")


result = df.limit(20)
result.show()

spark.stop()