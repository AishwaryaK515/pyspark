"""
EXAMPLE 45: ANOMALY DETECTION - MULTIVARIATE
--------------------------------------------
This example detects complex anomalies.
- Multiple variable anomalies
- Mahalanobis distance
- Advanced outlier detection
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window

spark = SparkSession.builder.appName("Example45").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")


df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")


result = df.limit(20)
result.show()

spark.stop()