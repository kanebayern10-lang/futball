import pandas as pd

# ── Load all 4 CSVs from the archive ───────────────────────────────────────────────
results = pd.read_csv(r"archive (1)\results.csv")
goalscorers = pd.read_csv(r"archive (1)\goalscorers.csv")
shootouts = pd.read_csv(r"archive (1)\shootouts.csv")
former_names = pd.read_csv(r"archive (1)\former_names.csv")

# ── Basic info ───────────────────────────────────────────────
'''print("=== results.csv ===")
print(results.shape)          # rows ..columns
print(results.head(3))
print(results.columns.tolist())

print("\n=== goalscorers.csv ===")
print(goalscorers.shape)
print(goalscorers.head(3))

print("\n=== shootouts.csv ===")
print(shootouts.shape)
print(shootouts.head(3))

print("\n=== former_names.csv ===")
print(former_names.shape)
print(former_names.head(3))'''

print(results.info())

print("\nMissing Values:")
print(results.isnull().sum())