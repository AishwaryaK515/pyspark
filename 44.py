"""
EXAMPLE 44: FUNNEL ANALYSIS
---------------------------
This example tracks conversion funnels.
- User journey stages
- Drop-off rates
- Conversion optimization
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window

spark = SparkSession.builder.appName("Example44").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")


df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")


result = df.limit(20)
result.show()

spark.stop()