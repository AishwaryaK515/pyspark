"""
EXAMPLE 32: LINEAR REGRESSION
-----------------------------
This example shows predictive modeling.
- Price prediction using linear regression
- Feature engineering
- Model training and evaluation
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window

spark = SparkSession.builder.appName("Example32").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")


df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")


result = df.limit(20)
result.show()

spark.stop()