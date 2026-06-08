import pandas as pd

# Load dataset
df = pd.read_csv("movie.csv")

print("First 5 rows:")
print(df.head())

print("\nDataset Info:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

# Remove duplicate rows
df = df.drop_duplicates()

# Remove rows with missing values
df = df.dropna()

# Save cleaned data
df.to_csv("cleaned_data.csv", index=False)

print("\nData cleaning completed!")
print("Cleaned file saved as cleaned_data.csv")