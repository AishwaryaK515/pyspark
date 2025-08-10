"""
EXAMPLE 2: SELECT AND RENAME COLUMNS
------------------------------------
This example shows how to select specific columns and rename them.
- Selects specific columns from DataFrame
- Renames columns using alias()
- Demonstrates column transformation
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder.appName("Example2_SelectRename").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")

df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")
print(f"Loaded {df.count()} records")


result = df.select(
    col("customer_id").alias("customer"),
    col("product_id").alias("product"),
    col("price").alias("amount"),
    col("quantity").alias("qty")
).limit(20)

result.show()
spark.stop()