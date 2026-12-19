
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = (
    PROJECT_DIR
    / "data"
    / "processed"
    / "nhanes_2021_2023_cleaned.csv"
)

df = pd.read_csv(DATA_FILE)

print("=" * 60)
print("CKD-RELATED VARIABLE INSPECTION")
print("=" * 60)

variables = [
    "URXUMA",
    "URXUCR",
    "URDACT",
    "LBXSCR",
    "RIDAGEYR",
    "RIAGENDR"
]

for column in variables:

    print("\n" + "-" * 50)
    print(f"VARIABLE: {column}")

    if column not in df.columns:
        print("Variable not found!")
        continue

    series = df[column]

    print("Total participants:", len(series))
    print("Available values:", series.notna().sum())
    print("Missing values:", series.isna().sum())
    print(
        "Missing percentage:",
        round(series.isna().mean() * 100, 2),
        "%"
    )

    print("\nDescriptive statistics:")
    print(series.describe())

print("\n" + "=" * 60)
print("CKD VARIABLE INSPECTION COMPLETED")
print("=" * 60)
