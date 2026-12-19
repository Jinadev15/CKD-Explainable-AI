
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent

CLEANED_FILE = (
    PROJECT_DIR
    / "data"
    / "processed"
    / "nhanes_2021_2023_cleaned.csv"
)

print("=" * 60)
print("CLEANED DATASET VERIFICATION")
print("=" * 60)

if not CLEANED_FILE.exists():
    raise FileNotFoundError(CLEANED_FILE)

df = pd.read_csv(CLEANED_FILE)

print("\n1. Dataset Shape")
print(df.shape)

print("\n2. Duplicate Participant IDs")
print(df["SEQN"].duplicated().sum())

print("\n3. Missing Values")
print(df.isna().sum().sum())

print("\n4. Remaining Tiny Values")

numeric_df = df.select_dtypes(include="number")

tiny_counts = (
    (numeric_df > 0) & (numeric_df < 1e-70)
).sum()

print(tiny_counts[tiny_counts > 0])

print("\n5. Zero Counts in Selected Variables")

selected_columns = [
    "RIDAGEYR",
    "WTMEC2YR",
    "WTPH2YR",
    "INDFMPIR",
    "URDACT",
    "URDUMALC",
    "URDUCRLC",
    "KIQ481",
    "LBDSGTLC",
    "LBDSTBLC"
]

for column in selected_columns:
    if column in df.columns:
        print(f"{column}: {(df[column] == 0).sum()}")

print("\n6. First Five Records")
print(df.head())

print("\n" + "=" * 60)
print("VERIFICATION COMPLETED")
print("=" * 60)
