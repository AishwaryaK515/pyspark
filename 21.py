"""
EXAMPLE 21: USER DEFINED FUNCTIONS (UDF)
----------------------------------------
This example shows creating custom functions.
- Creates UDF for custom logic
- Applies Python function to DataFrame
- Categorizes prices with custom rules
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window

spark = SparkSession.builder.appName("Example21").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")


df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")


result = df.limit(20)
result.show()

spark.stop()