from extract_data import extract_data
from transform_data import transform_data
from load_data import load_data

def run_etl():
    file_path = "../data/sales_data.csv"

    df = extract_data(file_path)
    df = transform_data(df)
    load_data(df)

    print("ETL Process Completed Successfully!")

if __name__ == "__main__":
    run_etl()
