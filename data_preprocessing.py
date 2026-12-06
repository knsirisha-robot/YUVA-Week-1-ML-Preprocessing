import pandas as pd

# Load the dataset
df = pd.read_csv("student_data.csv")

# Display the dataset
print("Original Dataset:")
print(df)

# Display dataset information
print("\nDataset Shape:")
print(df.shape)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate Records:")
print(df.duplicated())
