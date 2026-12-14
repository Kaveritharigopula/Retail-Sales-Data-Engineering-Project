
-- 1. Total Revenue
SELECT SUM(total_amount) AS total_revenue
FROM retail_project.silver_sales;

-- 2. Total Orders
SELECT COUNT(id) AS total_orders
FROM retail_project.silver_sales;

-- 3. Revenue by Product
SELECT
    product,
    SUM(total_amount) AS total_revenue
FROM retail_project.silver_sales
GROUP BY product
ORDER BY total_revenue DESC;

-- 4. Average Order Amount
SELECT AVG(total_amount) AS average_order_amount
FROM retail_project.silver_sales;

-- 5. Highest Revenue Product
SELECT
    product,
    SUM(total_amount) AS total_revenue
FROM retail_project.silver_sales
GROUP BY product
ORDER BY total_revenue DESC
LIMIT 1;

-- 6. Check NULL Values
SELECT *
FROM retail_project.silver_sales
WHERE name IS NULL;

-- 1. Total Revenue
SELECT SUM(total_amount) AS total_revenue
FROM retail_project.silver_sales;

-- 2. Total Orders
SELECT COUNT(id) AS total_orders
FROM retail_project.silver_sales;

-- 3. Revenue by Product
SELECT
    product,
    SUM(total_amount) AS total_revenue
FROM retail_project.silver_sales
GROUP BY product
ORDER BY total_revenue DESC;

-- 4. Average Order Amount
SELECT AVG(total_amount) AS average_order_amount
FROM retail_project.silver_sales;

-- 5. Highest Revenue Product
SELECT
    product,
    SUM(total_amount) AS total_revenue
FROM retail_project.silver_sales
GROUP BY product
ORDER BY total_revenue DESC
LIMIT 1;

-- 6. Check NULL Values
SELECT *
FROM retail_project.silver_sales
WHERE name IS NULL;
