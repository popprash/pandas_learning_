import pandas as pd

data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva', 'Frank', 'Grace', 'Hannah', 'Ian', 'Jack'],
    'Age': [24, 27, 22, 32, 29, 30, 25, 28, 31, 26],
    'City': ['New York', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix', 'Philadelphia', 'San Antonio', 'San Diego', 'Dallas', 'San Jose'],
    'Salary': [70000, 80000, 60000, 90000, 75000, 85000, 72000, 78000, 88000, 69000],
    'Performance_Score': [88, 92, 85, 95, 90, 91, 87, 89, 93, 86]
}

df = pd.DataFrame(data=data)
print(df)
df.drop(columns=['City'], inplace=True)  # removing a column
print("===========================================")
print(df)