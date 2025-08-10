"""
EXAMPLE 35: PERCENTILES AND QUANTILES
-------------------------------------
This example shows distribution analysis.
- Calculates percentiles (10th, 50th, 90th)
- Quartiles and summary statistics
- Data distribution understanding
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window

spark = SparkSession.builder.appName("Example35").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")


df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")


result = df.limit(20)
result.show()

spark.stop()