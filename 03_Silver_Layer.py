# Databricks notebook source
from pyspark.sql import functions as F

# Step 1: Read Bronze table
bronze_df = spark.table("retail_project.bronze_sales")

# Step 2: Remove duplicate records
silver_df = bronze_df.dropDuplicates(["id"])

# Step 3: Remove NULL customer names
silver_df = silver_df.filter(
    F.col("name").isNotNull()
)

# Step 4: Calculate total amount
silver_df = silver_df.withColumn(
    "total_amount",
    F.col("quantity") * F.col("price")
)

# Step 5: Save Silver table
silver_df.write \
    .format("delta") \
    .mode("overwrite") \
    .saveAsTable("retail_project.silver_sales")

# Step 6: Display cleaned data
display(silver_df)

# Step 7: Count records
print("Silver Records:", silver_df.count())
