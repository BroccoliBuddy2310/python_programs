# Data Manipulation

import pandas as pd
import numpy as np

student_data = {
    "Name": ["Amit","Riya","John","Sneha","Amit"],
    "Age": [22,23,np.nan,21,22],
    "Marks": [85, 90, 88, np.nan, 85],
    "Department": ["IT", "CS", "IT", "CS", "IT"]
}

df = pd.DataFrame(student_data)
print("Original Data: \n")
print(df)

# Checking missing values
print("\n Missing values: \n")
print(df.isnull().sum())

# Fill missing Age with mean age
df["Age"].fillna(df["Age"].mean(), inplace=True)

# Fill missing marks with 0
df["Marks"].fillna(0, inplace=True)

# Remove duplicate values
df.drop_duplicates(inplace=True)

print("\n Cleaned Data: \n")
print(df)

# Add new Column Grade
df["Grade"] = np.where(df["Marks"] >= 85, "A","B")

# Sort by marks
df.sort_values(by=["Marks"], ascending=False, inplace=True)

print("\n Data After Manipulation: \n")
print(df)

marks_array = df["Marks"].to_numpy()

print("\n Numpy Array of Marks: ")
print(marks_array)


print("\n Statistical Analysis Using Numpy: ")
print("Mean Marks: ", np.mean(marks_array))
print("Max Marks: ", np.max(marks_array))
print("Min Marks: ", np.min(marks_array))
print("Standard Deviation: ", np.std(marks_array))

grouped = df.groupby("Department")["Marks"].mean()
print("\n Average Marks by Department: \n")
print(grouped)
