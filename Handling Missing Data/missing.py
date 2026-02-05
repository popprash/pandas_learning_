import pandas as pd
data ={
    'Name': ['Alice', None, 'Charlie', 'David', 'Eve'],
    'Age': [25, 30, None, 35, 28],
    'City': ['New York', 'Los Angeles', 'Chicago', None, 'Houston']
}
df = pd.DataFrame(data)
print("Original DataFrame:")
print(df)

print(df.isnull())
print(df.isnull().sum())