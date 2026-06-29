import pandas as pd

df = pd.read_csv("dataset/netflix_titles.csv")

print("Original Shape:", df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

# Remove duplicates
df.drop_duplicates(inplace=True)

# Fill missing values
df["director"] = df["director"].fillna("Unknown")
df["cast"] = df["cast"].fillna("Unknown")
df["country"] = df["country"].fillna("Unknown")
df["rating"] = df["rating"].fillna("Not Rated")

# Convert date column
df["date_added"] = pd.to_datetime(df["date_added"], errors="coerce")

# Rename columns
df.columns = df.columns.str.lower().str.replace(" ", "_")

# Save cleaned dataset
df.to_csv("dataset/cleaned_netflix.csv", index=False)

print("\nCleaning Completed Successfully!")
print("Cleaned dataset saved as dataset/cleaned_netflix.csv")