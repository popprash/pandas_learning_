    import pandas as pd

    data = {
        'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva', 'Frank', 'Grace', 'Hannah', 'Ian', 'Jack'],
        'Age': [24, 27, 22, 32, 29, 30, 25, 28, 31, 26],
        'City': ['New York', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix', 'Philadelphia', 'San Antonio', 'San Diego', 'Dallas', 'San Jose'],
        'Salary': [70000, 80000, 60000, 90000, 75000, 85000, 72000, 78000, 88000, 69000]
    }

    df = pd.DataFrame(data=data)
    # checking for one columm where salary is greater than 75000
    gt75 = df[df['Salary'] > 75000]
    print(gt75)
    print("===========================================")
    # checking for multiple columns where age is less than 30
    lt30 = df[df['Age'] < 30][['Name', 'Age', 'City']]
    print(lt30)

    #using and and or operators
    print("===========================================")
    and_condition = df[(df['Age'] < 30) & (df['Salary'] > 75000)]
    print(and_condition)    
    print("===========================================")
    or_condition = df[(df['Age'] < 30) | (df['Salary'] > 75000)]
    print(or_condition)
