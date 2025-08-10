"""
EXAMPLE 3: SIMPLE AGGREGATION
-----------------------------
This example demonstrates groupBy and aggregation operations.
- Groups data by category
- Calculates sum, count, and average
- Orders results by total sales
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import sum, count, avg, desc, round as spark_round

spark = SparkSession.builder.appName("Example3_Aggregation").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")

df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")


result = df.groupBy("category").agg(
    spark_round(sum("price"), 2).alias("total_sales"),
    count("*").alias("transaction_count"),
    spark_round(avg("price"), 2).alias("avg_price")
).orderBy(desc("total_sales"))

result.show()
spark.stop()