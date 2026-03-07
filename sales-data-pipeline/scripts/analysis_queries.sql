CREATE DATABASE IF NOT EXISTS sales_pipeline_db;
USE sales_pipeline_db;

CREATE TABLE IF NOT EXISTS sales (
    order_id INT PRIMARY KEY,
    order_date DATE,
    customer_name VARCHAR(100),
    product VARCHAR(100),
    category VARCHAR(100),
    quantity INT,
    unit_price DECIMAL(10,2),
    total_price DECIMAL(10,2),
    region VARCHAR(100),
    year INT,
    month INT,
    month_name VARCHAR(20),
    avg_price_per_item DECIMAL(10,2)
);

-- total revenue
SELECT SUM(total_price) AS total_revenue
FROM sales;

-- revenue by category
SELECT category, SUM(total_price) AS revenue
FROM sales
GROUP BY category
ORDER BY revenue DESC;

-- top selling products
SELECT product, SUM(quantity) AS total_quantity
FROM sales
GROUP BY product
ORDER BY total_quantity DESC
LIMIT 10;

-- revenue by region
SELECT region, SUM(total_price) AS revenue
FROM sales
GROUP BY region
ORDER BY revenue DESC;

-- monthly revenue
SELECT year, month, SUM(total_price) AS monthly_revenue
FROM sales
GROUP BY year, month
ORDER BY year, month;
