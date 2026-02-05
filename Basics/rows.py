#head() and tail() functions for DataFrame-like

import pandas as pd
df = pd.read_json('sample_Data.json')
print(df.head(10))  # Output the first 10 row
print(df.tail(7))  # Output the last seven rows objects

print(df.info())  # Output the summary of the DataFrame

print(df.describe())  # Output the statistical summary of numerical columns

print("shape of the data:", df.shape)
print("size of the data:", df.size)
print("columns of the data:", df.columns)