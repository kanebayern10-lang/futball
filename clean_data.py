import pandas as pd

# Load data
results = pd.read_csv(r"archive (1)\results.csv")

# Convert date column
results["date"] = pd.to_datetime(results["date"])

# Remove matches with missing scores
results = results.dropna(subset=["home_score", "away_score"])

# Convert scores to integers
results["home_score"] = results["home_score"].astype(int)
results["away_score"] = results["away_score"].astype(int)

print("Shape after cleaning:")
print(results.shape)

print("\nData Types:")
print(results.dtypes)

print("\nFirst 5 rows:")
print(results.head())

# Save cleaned dataset
results.to_csv("clean_results.csv", index=False)

print("\nSaved as clean_results.csv")
print(results.shape)