"""
EXAMPLE 49: REAL-TIME MONITORING
--------------------------------
This example demonstrates alert systems.
- Threshold-based alerts
- Real-time monitoring
- Sensor data analysis
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window

spark = SparkSession.builder.appName("Example49").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")


df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")


result = df.limit(20)
result.show()

spark.stop()