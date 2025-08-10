"""
EXAMPLE 11: INNER JOIN
----------------------
This example demonstrates joining two DataFrames.
- Inner join between transactions and customers
- Combines data from multiple tables
- Shows customer details with transactions
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *

spark = SparkSession.builder.appName("Example11_InnerJoin").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")

transactions = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")
customers = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/customers.csv")


result = transactions.join(customers, on="customer_id", how="inner").select(
    "transaction_id", "customer_id", "name", "city", "price"
).limit(20)

result.show()
spark.stop()