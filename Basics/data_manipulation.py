import pandas as pd

mwo = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva', 'Frank', 'Grace', 'Hannah', 'Ian', 'Jack'],
    'Age': [24, 27, 22, 32, 29, 30, 25, 28, 31, 26],
    'City': ['New York', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix', 'Philadelphia', 'San Antonio', 'San Diego', 'Dallas', 'San Jose'],
    'Salary': [70000, 80000, 60000, 90000, 75000, 85000, 72000, 78000, 88000, 69000],
    'Performance_Score': [88, 92, 85, 95, 90, 91, 87, 89, 93, 86]
}

df = pd.DataFrame(data=mwo)
# print(df)
# seleting a particular column
print(df['Name'])
print("===========================================")
print(df[['Name', 'City']])  # selecting multiple columns

# adding a new column
df['Bonus'] = df['Salary'] * 0.1
print("===========================================")
print(df['Bonus'])

# using insert methiod to add a new column at a specific position
# df.insert(loc, column, value)
df.insert(2, 'Department', ['HR', 'IT', 'Finance', 'Marketing', 'Sales', 'Operations', 'R&D', 'Customer Service', 'Legal', 'Administration'])
print("===========================================")
print(df['Department'])
print("===========================================")
print(df)