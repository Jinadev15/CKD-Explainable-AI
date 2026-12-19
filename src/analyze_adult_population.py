
from pathlib import Path
import pandas as pd

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "nhanes_2021_2023_cleaned.csv"
)

# Load cleaned dataset
df = pd.read_csv(DATA_PATH)

# Required variables
required_columns = [
    "SEQN",
    "RIDAGEYR",
    "URDACT",
    "LBXSCR"
]

missing_columns = [
    col for col in required_columns
    if col not in df.columns
]

if missing_columns:
    raise ValueError(
        f"Missing required columns: {missing_columns}"
    )

# Convert relevant columns to numeric
for col in ["RIDAGEYR", "URDACT", "LBXSCR"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Population groups
adults = df[df["RIDAGEYR"] >= 18].copy()
children = df[df["RIDAGEYR"] < 18].copy()

# Adult laboratory data availability
adults_with_acr = adults["URDACT"].notna()
adults_with_serum_creatinine = adults["LBXSCR"].notna()

adults_with_both = (
    adults_with_acr & adults_with_serum_creatinine
)

# Display results
print("=" * 55)
print("ADULT POPULATION AND DATA AVAILABILITY")
print("=" * 55)

print(f"Total participants: {len(df)}")
print(f"Adult participants (18+): {len(adults)}")
print(f"Participants below 18: {len(children)}")

print("\nADULT LABORATORY DATA")
print("-" * 55)

print(
    f"Adults with ACR available: "
    f"{adults_with_acr.sum()}"
)

print(
    f"Adults with serum creatinine available: "
    f"{adults_with_serum_creatinine.sum()}"
)

print(
    f"Adults with BOTH measurements: "
    f"{adults_with_both.sum()}"
)

print("\nANALYSIS COMPLETED")
