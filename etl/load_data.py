from sqlalchemy import create_engine
import pandas as pd

DB_USER = "root"
DB_PASSWORD = "Trend28%40#$412"
DB_HOST = "localhost"
DB_PORT = "3306"
DB_NAME = "retail_dw"

ENGINE_URL = f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

def load_data(df):
    print("Loading data into MySQL...")

    engine = create_engine(ENGINE_URL)

    # Product Dimension
    products = df[['product_name', 'category']].drop_duplicates()
    products.to_sql('dim_product', con=engine, if_exists='append', index=False)

    # Store Dimension
    stores = df[['store_name', 'city', 'region']].drop_duplicates()
    stores.to_sql('dim_store', con=engine, if_exists='append', index=False)

    # Date Dimension
    dates = df[['date']].drop_duplicates().copy()
    dates['month'] = dates['date'].dt.month
    dates['year'] = dates['date'].dt.year
    dates['quarter'] = dates['date'].dt.quarter
    dates.rename(columns={'date': 'full_date'}, inplace=True)

    dates.to_sql('dim_date', con=engine, if_exists='append', index=False)

print("Data Loaded Successfully!")
