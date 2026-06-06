import pandas as pd

print("Loading Dataset...")

df = pd.read_csv("data/LoanDataset.csv")

print("Original Shape:", df.shape)

# Remove duplicates
df.drop_duplicates(inplace=True)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Fill missing values
df.fillna(0)

# Save cleaned dataset
df.to_csv("output/cleaned_loan_dataset.csv", index=False)

print("\nPipeline Completed Successfully")
print("Processed Shape:", df.shape)