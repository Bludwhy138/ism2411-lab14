"""
SELF-ASSESSMENT

1. Filling missing values feels the most ambiguous because it can change the data.
   Before making that decision, I would want to know why the values are missing
   and how important they are to the analysis.

2. My comments explain both what I did and why I did it. For example, I removed
   rows missing order_id or order_date because they are essential identifiers,
   and I removed quantity_sold values of 9999 because they are placeholder errors.

3. The most surprising thing was finding quantity_sold values of 9999 and
   negative revenues. The 9999 values were data entry errors, while the negative
   revenues represented customer returns.
"""

# ---Exercise 1---

import pandas as pd

# Exercise 1 Data Quality Issues
# Order ID has 31 missing values.
# Order Date has 25 missing values.
# Customer ID has 362 missing values.

df = pd.read_csv('data/messy_sales.csv')

df.info()
print(df.isnull().sum())

# ---Exercise 2---

df.columns = df.columns.str.lower().str.replace(' ', '_')

print(df.columns.tolist())

# ---Exercise 3---
#Missing quantity_sold values are filled with the column mean.
# Rows missing order_id or order_date are dropped because they are essential identifiers.

print("Shape before:", df.shape)

df['quantity_sold'] = df['quantity_sold'].fillna(df['quantity_sold'].mean())

df = df.dropna(subset=['order_id', 'order_date'])

# ---Exercise 4---

df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')

print("NaT dates:", df['order_date'].isna().sum())

df['unit_price'] = (
    df['unit_price']
    .str.replace('$', '', regex=False)
    .str.replace(',', '', regex=False)
    .astype(float)
)

df['quantity_sold'] = df['quantity_sold'].astype(int)

df['revenue'] = (df['unit_price'] * df['quantity_sold']).round(2)

print(df.dtypes)

# ---Exercise 5---

print("Duplicates:", df.duplicated().sum())

df = df.drop_duplicates()

print("Shape after removing duplicates:", df.shape)

# ---Exercise 6---

print(df.describe())
# Suspicious statistics:
# 1. Some revenue values are negative. These likely represent customer returns.
# 2. A quantity_sold value of 9999 is unrealistically high and appears to be a placeholder/error.

# Remove rows where quantity_sold is 9999 because it is clearly invalid data.
df = df[df['quantity_sold'] != 9999]

print("Shape after removing 9999 quantity rows:", df.shape)

# ---Exercise 7---

df.to_csv('data/clean_sales.csv', index=False)

df_check = pd.read_csv('data/clean_sales.csv')

print(df_check.info())

df_check = pd.read_csv(
    'data/clean_sales.csv',
    parse_dates=['order_date']
)

print(df_check.info())
