-- ============================================
-- Retail Sales Analytics Queries
-- ============================================

USE retail_dw;

-- --------------------------------------------
-- 1️⃣ Total Revenue
-- --------------------------------------------

SELECT 
    SUM(revenue) AS total_revenue
FROM fact_sales;


-- --------------------------------------------
-- 2️⃣ Total Quantity Sold
-- --------------------------------------------

SELECT 
    SUM(quantity) AS total_quantity
FROM fact_sales;


-- --------------------------------------------
-- 3️⃣ Average Revenue Per Sale
-- --------------------------------------------

SELECT 
    AVG(revenue) AS avg_revenue
FROM fact_sales;


-- --------------------------------------------
-- 4️⃣ Revenue by Product
-- --------------------------------------------

SELECT 
    p.product_name,
    SUM(f.revenue) AS total_revenue
FROM fact_sales f
JOIN dim_product p 
    ON f.product_id = p.product_id
GROUP BY p.product_name
ORDER BY total_revenue DESC;


-- --------------------------------------------
-- 5️⃣ Revenue by Region
-- --------------------------------------------

SELECT 
    s.region,
    SUM(f.revenue) AS total_revenue
FROM fact_sales f
JOIN dim_store s 
    ON f.store_id = s.store_id
GROUP BY s.region
ORDER BY total_revenue DESC;


-- --------------------------------------------
-- 6️⃣ Monthly Revenue Trend
-- --------------------------------------------

SELECT 
    d.year,
    d.month,
    SUM(f.revenue) AS monthly_revenue
FROM fact_sales f
JOIN dim_date d 
    ON f.date_id = d.date_id
GROUP BY d.year, d.month
ORDER BY d.year, d.month;


-- --------------------------------------------
-- 7️⃣ Top Selling Product (By Quantity)
-- --------------------------------------------

SELECT 
    p.product_name,
    SUM(f.quantity) AS total_quantity
FROM fact_sales f
JOIN dim_product p 
    ON f.product_id = p.product_id
GROUP BY p.product_name
ORDER BY total_quantity DESC
LIMIT 1;


-- --------------------------------------------
-- 8️⃣ Store Performance Analysis
-- --------------------------------------------

SELECT 
    s.store_name,
    s.city,
    SUM(f.revenue) AS total_revenue
FROM fact_sales f
JOIN dim_store s 
    ON f.store_id = s.store_id
GROUP BY s.store_name, s.city
ORDER BY total_revenue DESC;


-- --------------------------------------------
-- 9️⃣ Quarterly Revenue Analysis
-- --------------------------------------------

SELECT 
    d.year,
    d.quarter,
    SUM(f.revenue) AS quarterly_revenue
FROM fact_sales f
JOIN dim_date d 
    ON f.date_id = d.date_id
GROUP BY d.year, d.quarter
ORDER BY d.year, d.quarter;