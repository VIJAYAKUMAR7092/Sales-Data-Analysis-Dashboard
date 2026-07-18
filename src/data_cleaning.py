import pandas as pd

# Load dataset
df = pd.read_csv("dataset/sales_data.csv")

print("Original Shape:", df.shape)

# Remove duplicate rows
df.drop_duplicates(inplace=True)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Fill missing Postal Code (if any)
if "Postal Code" in df.columns:
    df["Postal Code"] = df["Postal Code"].fillna(0)

# Convert date columns
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])

# Remove rows with missing Sales or Profit
df.dropna(subset=["Sales", "Profit"], inplace=True)

# Save cleaned dataset
df.to_csv("dataset/cleaned_sales_data.csv", index=False)

print("\nCleaned Shape:", df.shape)
print("\n✅ Cleaned dataset saved as dataset/cleaned_sales_data.csv")