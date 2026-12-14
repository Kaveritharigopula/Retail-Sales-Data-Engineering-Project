# Retail Sales Data Engineering Project

## 1. Project Overview
This project analyzes retail sales data using Azure Databricks and PySpark.

## 2. Technologies Used
- Python
- PySpark
- SQL
- Azure Databricks
- Delta Lake
- Databricks Dashboards

## 3. Project Architecture

The project follows the Medallion Architecture:

- **Bronze Layer:** Stores raw sales data.
- **Silver Layer:** Cleans and transforms the data.
- **Gold Layer:** Aggregates sales data for analysis.

## 4. Data Transformations
- Removed duplicate records.
- Checked and handled NULL values.
- Calculated total_amount using quantity * price.
- Grouped sales by product.
- Calculated total revenue and quantity.

## 5. Dashboard Results
- Total Orders: 5
- Total Revenue: 92,000
- Laptop Revenue: 50,000
- Mobile Revenue: 30,000
- Keyboard Revenue: 6,000
- Headphones Revenue: 6,000

## 6. Project Outcome
Created a retail sales data pipeline using PySpark and Delta tables and visualized sales performance using a Databricks dashboard.