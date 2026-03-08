
import pandas as pd

data = pd.read_csv("../dataset/clean_healthcare_data.csv")

print("Average Hospital Stay by Disease")
print(data.groupby("Disease")["Length_of_Stay"].mean())

print("\nTreatment Outcome Distribution")
print(data.groupby("Treatment")["Outcome"].value_counts())
