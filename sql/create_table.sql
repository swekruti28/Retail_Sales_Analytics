USE retail_dw;
SHOW TABLES;

CREATE TABLE IF NOT EXISTS dim_product (
    product_id INT PRIMARY KEY AUTO_INCREMENT,
    product_name VARCHAR(100),
    category VARCHAR(50)
);

-- Store Dimension
CREATE TABLE IF NOT EXISTS dim_store (
    store_id INT PRIMARY KEY AUTO_INCREMENT,
    store_name VARCHAR(100),
    city VARCHAR(50),
    region VARCHAR(50)
);

-- Date Dimension
CREATE TABLE IF NOT EXISTS dim_date (
    date_id INT PRIMARY KEY AUTO_INCREMENT,
    full_date DATE,
    month INT,
    year INT,
    quarter INT
);

-- Sales Fact Table
CREATE TABLE IF NOT EXISTS fact_sales (
    sales_id INT PRIMARY KEY AUTO_INCREMENT,
    product_id INT,
    store_id INT,
    date_id INT,
    quantity INT,
    revenue DECIMAL(10,2),
    FOREIGN KEY (product_id) REFERENCES dim_product(product_id),
    FOREIGN KEY (store_id) REFERENCES dim_store(store_id),
    FOREIGN KEY (date_id) REFERENCES dim_date(date_id)
)
