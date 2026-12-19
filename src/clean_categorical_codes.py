
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]

INPUT_PATH = (
    PROJECT_ROOT / "data" / "processed"
    / "ckd_modeling_dataset.csv"
)

OUTPUT_PATH = (
    PROJECT_ROOT / "data" / "processed"
    / "ckd_modeling_dataset_cleaned.csv"
)

df = pd.read_csv(INPUT_PATH)

SPECIAL_CODE_COLUMNS = [
    "DIQ010",
    "BPQ020",
    "BPQ080",
    "BPQ101D"
]

print("=" * 60)
print("CATEGORICAL SPECIAL CODE CLEANING")
print("=" * 60)

print("\nBEFORE CLEANING")

for column in SPECIAL_CODE_COLUMNS:
    print(f"{column}: Code 9 count = {(df[column] == 9).sum()}")

# Convert code 9 into missing values
for column in SPECIAL_CODE_COLUMNS:
    df[column] = df[column].replace(9, float("nan"))

print("\nAFTER CLEANING")

for column in SPECIAL_CODE_COLUMNS:
    print(f"{column}: Code 9 count = {(df[column] == 9).sum()}")
    print(f"{column}: Missing count = {df[column].isna().sum()}")

# Save as a separate dataset
df.to_csv(OUTPUT_PATH, index=False)

print("\nDataset saved successfully:")
print(OUTPUT_PATH)

print("\nCLEANING COMPLETED")
