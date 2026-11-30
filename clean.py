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