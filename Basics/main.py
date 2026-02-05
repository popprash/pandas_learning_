import pandas as pd

# read data from CSV file
# data = pd.read_csv('sales_data_sample.csv', encoding='latin1')

# df = pd.read_excel('SampleSuperstore.xlsx')
df = pd.read_json("sample_Data.json")
print(df.head())
# print("Data read from CSV file: \n", data)
#GCFCS
