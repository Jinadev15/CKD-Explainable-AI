from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_PATH = (
    PROJECT_ROOT / "data" / "processed"
    / "ckd_modeling_dataset.csv"
)

df = pd.read_csv(DATA_PATH)

FEATURES = ["INDFMPIR", "BMXBMI", "BMXWAIST"]

print("=" * 60)
print("MISSING VALUE PATTERN ANALYSIS")
print("=" * 60)

# 1. Missingness summary
print("\n1. MISSING VALUE SUMMARY")

for col in FEATURES:
    missing = df[col].isna().sum()
    percentage = df[col].isna().mean() * 100

    print(f"{col}: {missing} ({percentage:.2f}%)")

# 2. Missingness combinations
print("\n2. MISSINGNESS COMBINATIONS")

missing_pattern = (
    df[FEATURES]
    .isna()
    .astype(int)
    .value_counts()
    .reset_index(name="participant_count")
)

print(missing_pattern.to_string(index=False))

# 3. Missing values by target class
print("\n3. MISSINGNESS BY TARGET CLASS")

for col in FEATURES:
    print(f"\n{col}")

    result = df.groupby("CKD_Pattern")[col].apply(
        lambda x: round(x.isna().mean() * 100, 2)
    )

    print(result)

# 4. Complete-case count
complete_cases = df[FEATURES].notna().all(axis=1).sum()

print("\n4. COMPLETE CASES")
print("Participants with all three values:", complete_cases)
print("Participants with at least one missing value:",
      len(df) - complete_cases)

print("\nANALYSIS COMPLETED")