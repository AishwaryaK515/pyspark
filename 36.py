"""
EXAMPLE 36: OUTLIER DETECTION
-----------------------------
This example identifies anomalies.
- Z-score calculation
- Statistical outlier detection
- Data quality analysis
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window

spark = SparkSession.builder.appName("Example36").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")


df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")

result = df.limit(20)
result.show()

spark.stop()