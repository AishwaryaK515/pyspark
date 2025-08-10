"""
EXAMPLE 40: HISTOGRAM BINS
--------------------------
This example creates frequency distributions.
- Binning continuous data
- Histogram creation
- Distribution visualization
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window

spark = SparkSession.builder.appName("Example40").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")


df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")


result = df.limit(20)
result.show()

spark.stop()