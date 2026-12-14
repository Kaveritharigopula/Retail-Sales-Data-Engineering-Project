# Databricks notebook source
from pyspark.sql import functions as F

# Step 1: Read Silver table
silver_df = spark.table("retail_project.silver_sales")

# Step 2: Calculate product-wise sales
gold_product_sales = silver_df.groupBy("product").agg(
    F.sum("total_amount").alias("total_revenue"),
    F.sum("quantity").alias("total_quantity")
)

# Step 3: Sort by revenue
gold_product_sales = gold_product_sales.orderBy(
    F.col("total_revenue").desc()
)

# Step 4: Save Gold table
gold_product_sales.write \
    .format("delta") \
    .mode("overwrite") \
    .saveAsTable("retail_project.gold_product_sales")

# Step 5: Display result
display(gold_product_sales)

gold_df = spark.table("retail_project.gold_product_sales")

total_revenue = gold_df.agg(
    F.sum("total_revenue").alias("total_sales")
)

display(total_revenue)
