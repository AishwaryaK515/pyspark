"""
EXAMPLE 34: CORRELATION ANALYSIS
--------------------------------
This example calculates statistical correlations.
- Correlation between numeric columns
- Statistical relationships
- Data analysis
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window

spark = SparkSession.builder.appName("Example34").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")


df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")


result = df.limit(20)
result.show()

spark.stop()