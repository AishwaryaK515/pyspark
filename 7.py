"""
EXAMPLE 7: DATE OPERATIONS
--------------------------
This example demonstrates date/time functions.
- Extracts year and month from date
- Groups by time periods
- Calculates monthly sales totals
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *

spark = SparkSession.builder.appName("Example7_DateOperations").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")

df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")


result = df.withColumn(
    "year", year("transaction_date")
).withColumn(
    "month", month("transaction_date")
).groupBy("year", "month").agg(
    round(sum("price"), 2).alias("monthly_sales"),
    count("*").alias("transaction_count")
).orderBy("year", "month")

result.show()
spark.stop()