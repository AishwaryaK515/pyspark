"""
EXAMPLE 12: LEFT JOIN
--------------------
This example shows left outer join operations.
- Left join keeps all records from left table
- Shows transactions with optional employee info
- Handles NULL values in join results
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *

spark = SparkSession.builder.appName("Example12_LeftJoin").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")

transactions = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/transactions.csv")
employees = spark.read.option("header", "true").option("inferSchema", "true").csv("common_data/employees.csv")


result = transactions.join(employees, on="employee_id", how="left").select(
    "transaction_id", "employee_id", "name", "department", "price"
).limit(20)

result.show()
spark.stop()