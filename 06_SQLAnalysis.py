# Databricks notebook source
# MAGIC %sql
# MAGIC -- SELECT *
# MAGIC -- FROM retail_project.silver_sales; 
# MAGIC
# MAGIC -- SELECT COUNT(*) AS total_orders
# MAGIC -- FROM retail_project.silver_sales;
# MAGIC
# MAGIC
# MAGIC -- SELECT SUM(total_amount) AS total_revenue
# MAGIC -- FROM retail_project.silver_sales; 
# MAGIC
# MAGIC
# MAGIC -- SELECT
# MAGIC --     product,
# MAGIC --     SUM(total_amount) AS total_revenue
# MAGIC -- FROM retail_project.silver_sales
# MAGIC -- GROUP BY product
# MAGIC -- ORDER BY total_revenue DESC;
# MAGIC
# MAGIC
# MAGIC -- SELECT
# MAGIC --     product,
# MAGIC --     SUM(total_amount) AS revenue
# MAGIC -- FROM retail_project.silver_sales
# MAGIC -- GROUP BY product
# MAGIC -- ORDER BY revenue DESC
# MAGIC -- LIMIT 1;
# MAGIC
# MAGIC -- SELECT
# MAGIC --     product,
# MAGIC --     SUM(total_amount) AS revenue
# MAGIC -- FROM retail_project.silver_sales
# MAGIC -- GROUP BY product
# MAGIC -- ORDER BY revenue ASC
# MAGIC -- LIMIT 1;
# MAGIC
# MAGIC
# MAGIC -- SELECT
# MAGIC --     AVG(total_amount) AS average_order_value
# MAGIC -- FROM retail_project.silver_sales;
# MAGIC
# MAGIC -- SELECT
# MAGIC --     MAX(total_amount) AS highest_order
# MAGIC -- FROM retail_project.silver_sales;
# MAGIC
# MAGIC -- SELECT
# MAGIC --     MIN(total_amount) AS lowest_order
# MAGIC -- FROM retail_project.silver_sales;
# MAGIC -- SELECT
# MAGIC --     product,
# MAGIC --     SUM(quantity) AS total_quantity
# MAGIC -- FROM retail_project.silver_sales
# MAGIC -- GROUP BY product
# MAGIC -- ORDER BY total_quantity DESC;
# MAGIC
# MAGIC -- SELECT *
# MAGIC -- FROM retail_project.silver_sales
# MAGIC -- WHERE total_amount > 10000;
# MAGIC
# MAGIC -- SELECT *
# MAGIC -- FROM retail_project.gold_sql_analysis
# MAGIC -- ORDER BY total_revenue DESC;
# MAGIC
# MAGIC -- SELECT *
# MAGIC -- FROM retail_project.silver_sales
# MAGIC -- WHERE total_amount BETWEEN 5000 AND 30000;
# MAGIC
# MAGIC -- SELECT *
# MAGIC -- FROM retail_project.silver_sales
# MAGIC -- WHERE name LIKE 'R%';
# MAGIC
# MAGIC -- SELECT
# MAGIC --     id,
# MAGIC --     COUNT(*) AS duplicate_count
# MAGIC -- FROM retail_project.bronze_sales
# MAGIC -- GROUP BY id
# MAGIC -- HAVING COUNT(*) > 1;
# MAGIC -- SELECT *
# MAGIC -- FROM retail_project.bronze_sales
# MAGIC -- WHERE name IS NULL;
# MAGIC
# MAGIC -- SELECT
# MAGIC --     product,
# MAGIC --     SUM(total_amount) AS revenue,
# MAGIC --     ROUND(
# MAGIC --         SUM(total_amount) * 100.0 /
# MAGIC --         (SELECT SUM(total_amount)
# MAGIC --          FROM retail_project.silver_sales),
# MAGIC --         2
# MAGIC --     ) AS revenue_percentage
# MAGIC -- FROM retail_project.silver_sales
# MAGIC -- GROUP BY product
# MAGIC -- ORDER BY revenue DESC;
# MAGIC
# MAGIC -- CREATE OR REPLACE TABLE retail_project.gold_sql_analysis
# MAGIC -- USING DELTA
# MAGIC -- AS
# MAGIC -- SELECT
# MAGIC --     product,
# MAGIC --     SUM(quantity) AS total_quantity,
# MAGIC --     SUM(total_amount) AS total_revenue,
# MAGIC --     COUNT(*) AS total_orders,
# MAGIC --     AVG(total_amount) AS average_revenue
# MAGIC -- FROM retail_project.silver_sales
# MAGIC -- GROUP BY product;
# MAGIC -- SELECT *
# MAGIC -- FROM retail_project.silver_sales
# MAGIC -- ORDER BY total_amount DESC
# MAGIC -- LIMIT 3;
# MAGIC
# MAGIC SELECT SUM(total_amount) AS total_revenue
# MAGIC FROM retail_project.silver_sales; 
# MAGIC
# MAGIC
# MAGIC SELECT COUNT(*) AS total_orders
# MAGIC FROM retail_project.silver_sales; 
# MAGIC SELECT
# MAGIC     product,
# MAGIC     SUM(total_amount) AS revenue
# MAGIC FROM retail_project.silver_sales
# MAGIC GROUP BY product
# MAGIC ORDER BY revenue DESC;
# MAGIC SELECT
# MAGIC     product,
# MAGIC     SUM(quantity) AS quantity_sold
# MAGIC FROM retail_project.silver_sales
# MAGIC GROUP BY product;
