\# 🛍️ Retail Sales Analytics Platform



\## 📌 Project Overview



The Retail Sales Analytics Platform is an end-to-end data analytics project built using Python and MySQL.  

It demonstrates how raw retail sales data can be transformed into meaningful business insights using a structured Data Warehouse and a Python-based analytics dashboard.



This project includes:



\- Star Schema Data Warehouse Design

\- ETL Pipeline (Extract, Transform, Load)

\- SQL Analytical Queries

\- KPI Dashboard Visualization



---



\## 🏗️ Architecture



Raw CSV Data  

⬇  

ETL Pipeline (Python)  

⬇  

MySQL Data Warehouse (Star Schema)  

⬇  

SQL Analytics Queries  

⬇  

Python Dashboard (Matplotlib)



---



\## 🗄️ Database Design



\### ⭐ Fact Table

\- `fact\_sales`

&nbsp; - Stores transactional sales data

&nbsp; - Contains revenue and quantity metrics



\### ⭐ Dimension Tables

\- `dim\_product`

\- `dim\_store`

\- `dim\_date`



The project follows a Star Schema model where:

\- Fact table stores measurable data

\- Dimension tables store descriptive attributes



---



\## ⚙️ ETL Pipeline



The ETL process is modular and divided into separate layers:



\### 1️⃣ Extract

\- Reads raw CSV data using Pandas



\### 2️⃣ Transform

\- Converts date column to proper format

\- Calculates revenue (if needed)

\- Cleans and prepares structured data



\### 3️⃣ Load

\- Inserts cleaned data into dimension tables

\- Maintains warehouse structure



\### ▶ Run ETL



```bash

cd etl

python etl\_pipeline.py

```



---



\## 📊 Analytics Dashboard



The dashboard provides the following insights:



\- Total Revenue (KPI)

\- Total Quantity Sold (KPI)

\- Average Revenue (KPI)

\- Revenue by Product (Bar Chart)

\- Revenue by Region (Bar Chart)

\- Monthly Revenue Trend (Line Chart)



Built using:

\- Pandas

\- Matplotlib



\### ▶ Run Dashboard



```bash

cd charts\_using\_py

python analytics\_dashboard.py

```



---



\## 📁 Project Structure



```

Retail\_Sales\_Analytics/

│

├── data/

│   └── sales\_data.csv

│

├── sql/

|   

│   ├── create\_schema.sql

│   ├── insert\_data.sql

│   └── analytics\_queries.sql

│

├── etl/

│   ├── extract\_data.py

│   ├── transform\_data.py

│   ├── load\_data.py

│   └── etl\_pipeline.py

│

├── charts\_using\_py/

│   └── analytics\_dashboard.py

│

├── screenshots/

│   └── dashboard.png

│

├── README.md

└── requirements.txt

```



---



\## 🛠️ Tech Stack



\- Python

\- Pandas

\- Matplotlib

\- MySQL

\- SQLAlchemy

\- PyMySQL



---



\## 📦 Installation



Install required libraries:



```bash

pip install -r requirements.txt

```



---



\## 🎯 Key Features



\- Star Schema Data Modeling

\- Modular ETL Pipeline

\- SQL Aggregation \& Joins

\- Business KPI Reporting

\- Multi-Chart Visualization Dashboard



---



\## 🚀 Future Improvements



\- Add fact table loading in ETL

\- Prevent duplicate inserts

\- Add logging instead of print statements

\- Deploy dashboard as web application (Streamlit)

\- Automate ETL using scheduler

\- Containerize using Docker



---



\## 👩‍💻 Author



Swekruti Satapathy  

Sudeshna sen

Final Year Computer Science Student  

Aspiring Data Engineer / Data Analyst

