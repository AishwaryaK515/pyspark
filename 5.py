"""
EXAMPLE 5: CALCULATE WITH TAX
-----------------------------
This example demonstrates column calculations.
- Calculates subtotal (price * quantity)
- Calculates tax amount
- Shows total with tax included
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, round as spark_round

spark = SparkSession.builder.appName("Example5_CalculateTax").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")

df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")


result = df.withColumn(
    "subtotal", spark_round(col("price") * col("quantity"), 2)
).withColumn(
    "tax_amount", spark_round(col("subtotal") * col("tax_rate"), 2)
).withColumn(
    "total_with_tax", spark_round(col("subtotal") + col("tax_amount"), 2)
).select("transaction_id", "price", "quantity", "tax_rate", "total_with_tax").limit(20)

result.show()
spark.stop()