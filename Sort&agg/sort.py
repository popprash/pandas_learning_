# # sorting data

# df.sort_values(by='age',True/false, inplace=True)  # sort by age
# df.sort_values(by=['age', 'name'])  # sort by age, then by name
# df.sort_values(by='age', ascending=False)  # sort by age in descending order
# df.sort_values(by='age', inplace=True)  # sort by age and modify the original DataFrame

import pandas as pd
data = {
    'name': ['Alice', 'Bob', 'Charlie', 'David'],
    'age': [85, 47, 95, 40],
    'score': [85, 90, 95, 80],
    'salary': [50000, 60000, 70000, 80000]
}
df = pd.DataFrame(data)

# sort by age
sorted_by_age = df.sort_values(by='age') #ascesnding order by default
sorted_by_age_desc = df.sort_values(by='age', ascending=False) #descending order    


print("Sorted by age:")
print(sorted_by_age)

print("-------------------")
df.sort_values(by=['age', 'name'], inplace=True) # sort by age, then by name and modify the original DataFrame
print("Sorted by age and name:")
print(df)