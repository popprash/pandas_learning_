"""
df.[column_name].agg(function)  # apply an aggregation function to a column
df.agg({'column_name': function})  # apply an aggregation function to a column using a dictionary
df.agg({'column1': function1, 'column2': function2})  # apply different aggregation functions to different columns using a dictionary
"""


import pandas as pd
data = {
    'name': ['Alice', 'Bob', 'Charlie', 'David'],
    'age': [85, 47, 95, 40],
    'score': [85, 90, 95, 80],
    'salary': [50000, 60000, 70000, 80000]
}
df = pd.DataFrame(data)
df['salary'].agg('mean')  # calculate the mean salary
df.agg({'age': 'mean', 'score': 'max'})  # calculate the mean age and the maximum score
print("Mean salary:", df['salary'].agg('mean'))
print("Mean age and max score:")
print(df.agg({'age': 'mean', 'score': 'max'}))