import pandas as pd
def transform_data(df):
    print("Transforming data...")

    # Convert date column
    df['date'] = pd.to_datetime(df['date'])

    # Create revenue if not exists
    if 'revenue' not in df.columns and 'quantity' in df.columns and 'price' in df.columns:
        df['revenue'] = df['quantity'] * df['price']

    return df
