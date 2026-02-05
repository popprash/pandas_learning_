import pandas as pd
data = {
    "Name": ["Alice", "Bob", "Charlie"],
    "Age": [25, 30, 35],
    "City": ["New York", "Los Angeles", "Chicago"]
}

df = pd.DataFrame(data)
print("DataFrame to be saved:\n", df)
# Save DataFrame to a CSV file
df.to_csv('output_data.csv', index=False)
# Save DataFrame to a JSON file
df.to_json('output_data.json', orient='records')
# Save DataFrame to an Excel file
df.to_excel('output_data.xlsx', index=False)