import pandas as pd
import matplotlib.pyplot as plt
import mysql.connector

# ----------------------------
# 1️⃣ Connect to MySQL
# ----------------------------

conn = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="Trend28@#$412",   # your password
    database="retail_dw"
)

print("Connected Successfully")

# ----------------------------
# 2️⃣ KPI SECTION
# ----------------------------

kpi1 = pd.read_sql("SELECT SUM(revenue) AS total_revenue FROM fact_sales", conn)
kpi2 = pd.read_sql("SELECT SUM(quantity) AS total_quantity FROM fact_sales", conn)
kpi3 = pd.read_sql("SELECT AVG(revenue) AS avg_revenue FROM fact_sales", conn)

total_revenue = kpi1['total_revenue'][0]
total_quantity = kpi2['total_quantity'][0]
avg_revenue = kpi3['avg_revenue'][0]

print("Total Revenue:", total_revenue)
print("Total Quantity Sold:", total_quantity)
print("Average Revenue:", avg_revenue)

# ----------------------------
# 3️⃣ Revenue by Product
# ----------------------------

query_product = """
SELECT p.product_name, SUM(f.revenue) AS revenue
FROM fact_sales f
JOIN dim_product p ON f.product_id = p.product_id
GROUP BY p.product_name
"""

df_product = pd.read_sql(query_product, conn)

# ----------------------------
# 4️⃣ Monthly Revenue Trend
# ----------------------------

query_month = """
SELECT d.month, SUM(f.revenue) AS revenue
FROM fact_sales f
JOIN dim_date d ON f.date_id = d.date_id
GROUP BY d.month
ORDER BY d.month
"""

df_month = pd.read_sql(query_month, conn)

# ----------------------------
# 5️⃣ Revenue by Region
# ----------------------------

query_region = """
SELECT s.region, SUM(f.revenue) AS revenue
FROM fact_sales f
JOIN dim_store s ON f.store_id = s.store_id
GROUP BY s.region
"""

df_region = pd.read_sql(query_region, conn)

# ----------------------------
# 6️⃣ Create Combined Dashboard
# ----------------------------

plt.style.use('ggplot')                 # style first
plt.figure(figsize=(12,8))              # create figure
plt.suptitle("Retail Sales Analytics Dashboard", fontsize=16)

# Chart 1: Revenue by Product
plt.subplot(2,2,1)
plt.bar(df_product['product_name'], df_product['revenue'])
plt.title("Revenue by Product")
plt.xticks(rotation=45)

# Chart 2: Monthly Revenue Trend
plt.subplot(2,2,2)
plt.plot(df_month['month'], df_month['revenue'], marker='o')
plt.title("Monthly Revenue Trend")

# Chart 3: Revenue by Region
plt.subplot(2,2,3)
plt.bar(df_region['region'], df_region['revenue'])
plt.title("Revenue by Region")

# KPI Text inside dashboard
plt.figtext(
    0.5, 0.90,
    f"Total Revenue: {total_revenue} | Total Quantity: {total_quantity} | Avg Revenue: {round(avg_revenue,2)}",
    ha='center', fontsize=10
)

plt.tight_layout(rect=[0,0,1,0.95])
plt.show()

conn.close()
