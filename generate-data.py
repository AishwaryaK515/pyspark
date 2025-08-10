#!/usr/bin/env python3
"""
Generate common dataset files that will be used by all 50 examples
This creates CSV files with consistent data for all examples to use
"""

import pandas as pd
import random
from datetime import datetime, timedelta
import os

# Create output directory
output_dir = "common_data"
os.makedirs(output_dir, exist_ok=True)

print("Generating common datasets...")

print("Creating transactions.csv...")
transactions_data = []
base_date = datetime.now() - timedelta(days=365)
categories = ["Electronics", "Clothing", "Food", "Books", "Sports", "Home", "Toys", "Beauty", "Auto", "Garden"]
regions = ["North", "South", "East", "West", "Central"]
payment_methods = ["Credit", "Debit", "Cash", "PayPal", "Crypto"]

for i in range(10000):
    transaction_date = base_date + timedelta(days=random.randint(0, 365))
    transactions_data.append({
        "transaction_id": f"TXN_{i:06d}",
        "customer_id": f"CUST_{random.randint(1, 1000):04d}",
        "product_id": f"Product_{random.randint(1, 100)}",
        "category": random.choice(categories),
        "region": random.choice(regions),
        "quantity": random.randint(1, 10),
        "price": round(random.uniform(10, 1000), 2),
        "discount": round(random.uniform(0, 0.3), 2),
        "rating": round(random.uniform(1, 5), 1),
        "transaction_date": transaction_date.strftime("%Y-%m-%d"),
        "timestamp": transaction_date.strftime("%Y-%m-%d %H:%M:%S"),
        "payment_method": random.choice(payment_methods),
        "shipping_cost": round(random.uniform(0, 50), 2),
        "tax_rate": round(random.uniform(0.05, 0.15), 3),
        "warehouse_id": f"WH_{random.randint(1, 10):02d}",
        "employee_id": f"EMP_{random.randint(1, 100):03d}",
        "is_returned": random.choice([True, False]) if random.random() > 0.9 else False,
        "customer_age": random.randint(18, 80),
        "customer_segment": random.choice(["Premium", "Regular", "New"]),
        "product_weight": round(random.uniform(0.1, 50), 2),
        "delivery_days": random.randint(1, 14)
    })

transactions_df = pd.DataFrame(transactions_data)
transactions_df.to_csv(f"{output_dir}/transactions.csv", index=False)
print(f"✓ Created {output_dir}/transactions.csv with {len(transactions_df)} records")

print("Creating customers.csv...")
customers_data = []
for i in range(1, 1001):
    customers_data.append({
        "customer_id": f"CUST_{i:04d}",
        "name": f"Customer_{i}",
        "email": f"customer{i}@example.com",
        "phone": f"555-{random.randint(1000, 9999)}",
        "city": f"City_{random.randint(1, 50)}",
        "state": f"State_{random.randint(1, 20)}",
        "zip_code": f"{random.randint(10000, 99999)}",
        "registration_date": (base_date - timedelta(days=random.randint(0, 730))).strftime("%Y-%m-%d"),
        "loyalty_points": random.randint(0, 10000),
        "preferred_payment": random.choice(["Credit", "Debit", "PayPal"]),
        "customer_type": random.choice(["Individual", "Business"]),
        "credit_limit": round(random.uniform(1000, 50000), 2)
    })

customers_df = pd.DataFrame(customers_data)
customers_df.to_csv(f"{output_dir}/customers.csv", index=False)
print(f"✓ Created {output_dir}/customers.csv with {len(customers_df)} records")

print("Creating employees.csv...")
employees_data = []
departments = ["Sales", "Marketing", "IT", "HR", "Finance", "Operations", "Customer Service"]
for i in range(1, 101):
    employees_data.append({
        "employee_id": f"EMP_{i:03d}",
        "name": f"Employee_{i}",
        "department": random.choice(departments),
        "salary": random.randint(30000, 150000),
        "hire_date": (base_date - timedelta(days=random.randint(0, 3650))).strftime("%Y-%m-%d"),
        "manager_id": f"EMP_{random.randint(1, 20):03d}" if i > 20 else None,
        "location": random.choice(regions),
        "performance_score": round(random.uniform(1, 10), 1),
        "email": f"employee{i}@company.com",
        "phone": f"555-{random.randint(1000, 9999)}"
    })

employees_df = pd.DataFrame(employees_data)
employees_df.to_csv(f"{output_dir}/employees.csv", index=False)
print(f"✓ Created {output_dir}/employees.csv with {len(employees_df)} records")

print("Creating products.csv...")
products_data = []
for i in range(1, 101):
    products_data.append({
        "product_id": f"Product_{i}",
        "product_name": f"Product Name {i}",
        "category": random.choice(categories),
        "subcategory": f"Subcat_{random.randint(1, 20)}",
        "brand": f"Brand_{random.randint(1, 30)}",
        "cost": round(random.uniform(5, 500), 2),
        "list_price": round(random.uniform(10, 1000), 2),
        "weight": round(random.uniform(0.1, 50), 2),
        "supplier_id": f"SUP_{random.randint(1, 20):03d}",
        "min_stock": random.randint(10, 100),
        "max_stock": random.randint(100, 1000)
    })

products_df = pd.DataFrame(products_data)
products_df.to_csv(f"{output_dir}/products.csv", index=False)
print(f"✓ Created {output_dir}/products.csv with {len(products_df)} records")

print("Creating inventory.csv...")
inventory_data = []
for product_id in [f"Product_{i}" for i in range(1, 101)]:
    for warehouse_id in [f"WH_{i:02d}" for i in range(1, 11)]:
        inventory_data.append({
            "product_id": product_id,
            "warehouse_id": warehouse_id,
            "stock_quantity": random.randint(0, 1000),
            "reorder_level": random.randint(50, 200),
            "last_restocked": (base_date + timedelta(days=random.randint(0, 365))).strftime("%Y-%m-%d"),
            "bin_location": f"A{random.randint(1,10)}-B{random.randint(1,20)}"
        })

inventory_df = pd.DataFrame(inventory_data)
inventory_df.to_csv(f"{output_dir}/inventory.csv", index=False)
print(f"✓ Created {output_dir}/inventory.csv with {len(inventory_df)} records")

print("Creating time_series.csv...")
time_series_data = []
for i in range(365):
    current_date = base_date + timedelta(days=i)
    for hour in range(24):
        time_series_data.append({
            "timestamp": current_date.replace(hour=hour).strftime("%Y-%m-%d %H:%M:%S"),
            "metric_value": round(random.gauss(100, 20), 2),
            "sensor_id": f"SENSOR_{random.randint(1, 10):02d}",
            "temperature": round(random.gauss(25, 5), 1),
            "humidity": round(random.gauss(60, 15), 1),
            "pressure": round(random.gauss(1013, 10), 1),
            "wind_speed": round(random.uniform(0, 30), 1),
            "visibility": round(random.uniform(1, 10), 1)
        })

time_series_df = pd.DataFrame(time_series_data)
time_series_df.to_csv(f"{output_dir}/time_series.csv", index=False)
print(f"✓ Created {output_dir}/time_series.csv with {len(time_series_df)} records")

print("\nCreating metadata.txt...")
with open(f"{output_dir}/metadata.txt", "w") as f:
    f.write("Common Data Files Generated\n")
    f.write("="*50 + "\n\n")
    f.write(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
    f.write("Files created:\n")
    f.write(f"1. transactions.csv - {len(transactions_df)} records\n")
    f.write(f"2. customers.csv - {len(customers_df)} records\n")
    f.write(f"3. employees.csv - {len(employees_df)} records\n")
    f.write(f"4. products.csv - {len(products_df)} records\n")
    f.write(f"5. inventory.csv - {len(inventory_df)} records\n")
    f.write(f"6. time_series.csv - {len(time_series_df)} records\n")
    f.write("\n" + "="*50 + "\n")
    f.write("Column descriptions:\n\n")
    
    f.write("TRANSACTIONS.CSV:\n")
    for col in transactions_df.columns:
        f.write(f"  - {col}: {transactions_df[col].dtype}\n")
    
    f.write("\nCUSTOMERS.CSV:\n")
    for col in customers_df.columns:
        f.write(f"  - {col}: {customers_df[col].dtype}\n")
    
    f.write("\nEMPLOYEES.CSV:\n")
    for col in employees_df.columns:
        f.write(f"  - {col}: {employees_df[col].dtype}\n")

print(f"✓ Created {output_dir}/metadata.txt")

print("\n" + "="*50)
print("All data files generated successfully!")
print(f"Location: {os.path.abspath(output_dir)}/")
print("="*50)