import sqlite3
import pandas as pd

df = pd.read_csv('sales_raw.csv')
print('Raw rows:', len(df))

df = df.drop_duplicates()
df['region'] = df['region'].str.strip().str.title()
# Two date formats are present, so read each one explicitly
iso = pd.to_datetime(df['order_date'], format='%Y-%m-%d', errors='coerce')
dmy = pd.to_datetime(df['order_date'], format='%d/%m/%Y', errors='coerce')
df['order_date'] = iso.fillna(dmy).dt.strftime('%Y-%m-%d')
# Rows with no quantity cannot be counted as sales
df = df.dropna(subset=['quantity', 'order_date'])
df['quantity'] = df['quantity'].astype(int)
df['sales'] = df['quantity'] * df['unit_price']

assert df['order_id'].is_unique
print('Clean rows:', len(df))
df.to_csv('sales_clean.csv', index=False)
with sqlite3.connect('sales.db') as con:
    df.to_sql('sales', con, index=False, if_exists='replace')
