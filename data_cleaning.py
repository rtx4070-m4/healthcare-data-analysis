
import pandas as pd

data = pd.read_csv("../dataset/healthcare_data.csv")

data['Admission_Date'] = pd.to_datetime(data['Admission_Date'])
data['Discharge_Date'] = pd.to_datetime(data['Discharge_Date'])

data['Length_of_Stay'] = (data['Discharge_Date'] - data['Admission_Date']).dt.days

data = data.drop_duplicates()

data.to_csv("../dataset/clean_healthcare_data.csv", index=False)

print("Data cleaned successfully")
