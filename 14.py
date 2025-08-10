"""
EXAMPLE 14: RUNNING TOTAL
-------------------------
This example shows cumulative calculations.
- Calculates daily sales totals
- Computes running/cumulative sum
- Uses window functions with unbounded preceding
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window

spark = SparkSession.builder.appName("Example14_RunningTotal").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")

df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")


daily_sales = df.groupBy("transaction_date").agg(
    round(sum("price"), 2).alias("daily_sales")
).orderBy("transaction_date")

window_spec = Window.orderBy("transaction_date").rowsBetween(Window.unboundedPreceding, Window.currentRow)
result = daily_sales.withColumn(
    "cumulative_sales", sum("daily_sales").over(window_spec)
).limit(30)

result.show(30)
spark.stop()