
# YUVA Internship - Week 1
# Python for Machine Learning and Data Preprocessing

import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler

# STEP 1: Load the original dataset
df = pd.read_csv("student_data.csv")

print("Original Dataset:")
print(df)

print("\nDataset Shape:")
print(df.shape)

# STEP 2: Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# STEP 3: Handle missing values
df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Attendance"] = df["Attendance"].fillna(
    df["Attendance"].mean()
)

print("\nDataset after handling missing values:")
print(df)

# STEP 4: Remove duplicate records
df = df.drop_duplicates(
    subset=["Age", "Study_Hours", "Attendance", "City", "Marks"],
    keep="first"
)

print("\nRows after removing duplicates:", len(df))

print("\nDataset after removing duplicates:")
print(df)

# STEP 5: Encode categorical data
df = pd.get_dummies(
    df,
    columns=["City"],
    dtype=int
)

print("\nDataset after encoding:")
print(df)

# STEP 6: Normalize numerical features
columns_to_scale = ["Age", "Study_Hours", "Attendance"]

scaler = MinMaxScaler()

df[[
    "Age_Normalized",
    "Study_Hours_Normalized",
    "Attendance_Normalized"
]] = scaler.fit_transform(df[columns_to_scale])

print("\nDataset after normalization:")
print(df)

# STEP 7: Select features and target
selected_features = [
    "Age_Normalized",
    "Study_Hours_Normalized",
    "Attendance_Normalized",
    "City_Bengaluru",
    "City_Delhi",
    "City_Mysuru"
]

X = df[selected_features]
y = df["Marks"]

print("\nFeature Data:")
print(X)

print("\nTarget Data:")
print(y)

# STEP 8: Exploratory Data Analysis
print("\nStatistical Summary:")
print(df.describe())

print("\nAverage Marks:")
print(df["Marks"].mean())

print("\nHighest Marks:")
print(df["Marks"].max())

print("\nCorrelation:")
correlation = df[
    ["Study_Hours", "Attendance", "Marks"]
].corr()

print(np.round(correlation, 2))

# STEP 9: Export the cleaned dataset
df.to_csv("student_data_cleaned.csv", index=False)

print("\nFinal cleaned dataset saved successfully!")
