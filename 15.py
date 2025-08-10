"""
EXAMPLE 15: STATISTICAL MEASURES
--------------------------------
This example demonstrates statistical aggregations.
- Calculates mean, median, standard deviation
- Uses percentile_approx for quartiles
- Groups statistics by region
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *

spark = SparkSession.builder.appName("Example15_Statistics").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")

df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")


result = df.groupBy("region").agg(
    count("*").alias("count"),
    mean("price").alias("mean_price"),
    stddev("price").alias("std_dev"),
    expr("percentile_approx(price, 0.5)").alias("median"),
    min("price").alias("min"),
    max("price").alias("max")
)

result.show()
spark.stop()