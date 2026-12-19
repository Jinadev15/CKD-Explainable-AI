
from pathlib import Path
import pandas as pd

# Project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Input and output files
INPUT_FILE = (
    PROJECT_DIR
    / "data"
    / "processed"
    / "nhanes_2021_2023_merged.csv"
)

OUTPUT_FILE = (
    PROJECT_DIR
    / "data"
    / "processed"
    / "nhanes_2021_2023_cleaned.csv"
)

# Exact value caused by pandas XPORT zero-reading issue
TINY_VALUE = 5.397605346934028e-79

print("=" * 60)
print("NHANES DATA CLEANING")
print("=" * 60)

# Check input file
if not INPUT_FILE.exists():
    raise FileNotFoundError(f"Input file not found: {INPUT_FILE}")

# Load merged dataset
df = pd.read_csv(INPUT_FILE)

print("\nOriginal dataset shape:", df.shape)

# Count tiny values before cleaning
numeric_columns = df.select_dtypes(include="number").columns

tiny_counts = (
    df[numeric_columns] == TINY_VALUE
).sum()

total_tiny = int(tiny_counts.sum())

print("\nTiny values found:", total_tiny)

print("\nColumns containing tiny values:")
print(tiny_counts[tiny_counts > 0])

# Replace only the exact pandas XPORT artifact with zero
df[numeric_columns] = df[numeric_columns].replace(
    TINY_VALUE, 0.0
)

# Check remaining tiny values
remaining_tiny = int(
    (df[numeric_columns] == TINY_VALUE).sum().sum()
)

# Check missing values
missing_before = int(
    pd.read_csv(INPUT_FILE).isna().sum().sum()
)

missing_after = int(df.isna().sum().sum())

# Save as a separate cleaned file
df.to_csv(OUTPUT_FILE, index=False)

print("\n" + "=" * 60)
print("CLEANING SUMMARY")
print("=" * 60)

print("Original rows:", len(df))
print("Original columns:", len(df.columns))
print("Tiny values replaced:", total_tiny)
print("Remaining tiny values:", remaining_tiny)
print("Missing values before:", missing_before)
print("Missing values after:", missing_after)

print("\nCleaned dataset saved at:")
print(OUTPUT_FILE)

print("\nCLEANING COMPLETED")
