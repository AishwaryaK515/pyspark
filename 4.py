"""
EXAMPLE 4: MULTIPLE FILTER CONDITIONS
-------------------------------------
This example shows how to apply multiple filter conditions.
- Combines multiple conditions with AND (&)
- Uses isin() for checking multiple values
- Filters on price, quantity, and region
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder.appName("Example4_MultipleConditions").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")

df = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")


result = df.filter(
    (col("price") > 100) & 
    (col("quantity") > 2) & 
    (col("region").isin(["North", "South"]))
).select("transaction_id", "price", "quantity", "region").limit(20)

result.show()
print(f"Total matching: {result.count()}")
spark.stop()