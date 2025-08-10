"""
EXAMPLE 28: REGEX PATTERN MATCHING
----------------------------------
This example shows advanced pattern matching.
- Complex regex patterns
- Email domain extraction
- Product code parsing
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window

spark = SparkSession.builder.appName("Example28").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")


df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")


result = df.limit(20)
result.show()

spark.stop()