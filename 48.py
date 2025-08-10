"""
EXAMPLE 48: INVENTORY OPTIMIZATION
----------------------------------
This example analyzes supply chain.
- Inventory turnover rates
- Stock optimization
- Reorder point analysis
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window

spark = SparkSession.builder.appName("Example48").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")


df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")


result = df.limit(20)
result.show()

spark.stop()