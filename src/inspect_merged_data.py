
from pathlib import Path
import pandas as pd

# Locate the merged dataset
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_DIR / "data" / "processed" / "nhanes_2021_2023_merged.csv"

# Load dataset
df = pd.read_csv(DATA_FILE)

print("=" * 50)
print("MERGED DATASET INSPECTION")
print("=" * 50)

# 1. Dataset dimensions
print("\n1. Dataset Shape:")
print(df.shape)

# 2. First five records
print("\n2. First Five Records:")
print(df.head())

# 3. Participant ID validation
print("\n3. Participant ID Check:")
print("Total IDs:", df["SEQN"].count())
print("Unique IDs:", df["SEQN"].nunique())
print("Duplicate IDs:", df["SEQN"].duplicated().sum())

# 4. Missing values
print("\n4. Missing Values:")
print("Total missing values:", df.isnull().sum().sum())
print("\nColumns with most missing values:")
print(df.isnull().sum().sort_values(ascending=False).head(15))

# 5. Column information
print("\n5. Dataset Information:")
print(df.info())

print("\nInspection completed!")





# 6. Missing-value percentage for every column
print("\n6. Missing Value Percentage:")

missing_percentage = (
    df.isnull().mean() * 100
).sort_values(ascending=False)

print(missing_percentage.to_string())


# 7. Check tiny SAS-encoded values
print("\n7. Special SAS Value Check:")

numeric_df = df.select_dtypes(include="number")

tiny_values = (
    (numeric_df > 0) &
    (numeric_df < 1e-70)
).sum()

tiny_values = tiny_values[tiny_values > 0].sort_values(
    ascending=False
)

print(tiny_values.to_string())



# 8. Inspect special values in selected variables

special_columns = [
    "RIDAGEYR",
    "WTMEC2YR",
    "WTPH2YR",
    "INDFMPIR",
    "RIDAGEMN",
    "RIDEXAGM",
    "URDACT",
    "URDUMALC",
    "URDUCRLC",
    "KIQ481"
]

print("\n8. Special Value Details:")

for column in special_columns:
    tiny = df.loc[
        (df[column] > 0) & (df[column] < 1e-70),
        column
    ]

    if not tiny.empty:
        print(f"\n{column}")
        print("Count:", len(tiny))
        print("Unique tiny values:", tiny.unique())
