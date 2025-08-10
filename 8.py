"""
EXAMPLE 8: STRING PATTERN EXTRACTION
------------------------------------
This example shows regex and string operations.
- Extracts numbers from product IDs using regex
- Demonstrates regexp_extract function
- Filters based on extracted values
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *

spark = SparkSession.builder.appName("Example8_StringOperations").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")

df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")


result = df.withColumn(
    "product_number", regexp_extract("product_id", r"(\d+)", 1).cast("int")
).filter(col("product_number") <= 20).select(
    "product_id", "product_number", "category", "price"
).limit(20)

result.show()
spark.stop()