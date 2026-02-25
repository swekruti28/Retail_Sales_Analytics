INSERT INTO dim_product (product_name, category)
VALUES 
('Laptop', 'Electronics'),
('Phone', 'Electronics'),
('Shoes', 'Fashion');

INSERT INTO dim_store (store_name, city, region)
VALUES
('Store A', 'Delhi', 'North'),
('Store B', 'Mumbai', 'West');

INSERT INTO dim_date (full_date, month, year, quarter)
VALUES
('2024-01-01', 1, 2024, 1),
('2024-02-01', 2, 2024, 1);
INSERT INTO fact_sales (product_id, store_id, date_id, quantity, revenue)
VALUES (1,1,1,5,50000.00),
       (2,1,2,10,70000.00),
       (3,2,1,8,20000.00);
     INSERT INTO dim_date (full_date, month, year, quarter)
VALUES 
('2024-03-01', 3, 2024, 1),
('2024-04-01', 4, 2024, 2);

INSERT INTO fact_sales (product_id, store_id, date_id, quantity, revenue)
VALUES
(1,1,3,7,60000.00),
(2,2,4,9,75000.00);