import pandas as pd
data ={
    'Name': ['Alice', None, 'Charlie', 'David', 'Eve'],
    'Age': [25, 30, None, 35, 28],
    'City': ['New York', 'Los Angeles', 'Chicago', None, 'Houston']
}
df = pd.DataFrame(data)
print("Original DataFrame:")
print(df)
# dropna()
print("==================================")
print("\nDataFrame after dropping rows with missing values:")
# df.dropna(inplace=True)
df['Age'] = df['Age'].fillna(df['Age'].mean())


print(df)

