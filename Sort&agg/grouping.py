import pandas as pd
data ={
    'name': ['Alice', 'Bob', 'Charlie', 'David'],
    'age': [85, 47, 95, 40],
    'score': [85, 90, 95, 80],
    'salary': [50000, 60000, 70000, 80000]
}
df = pd.DataFrame(data) 
# grouping 
grouped = df.groupby('age')['salary'].mean()
print(grouped)
age_salary_sum = df.groupby(['age','name'])['salary'].sum()
print(age_salary_sum)