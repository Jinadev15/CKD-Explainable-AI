from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_PATH = (
    PROJECT_ROOT / "data" / "processed"
    / "nhanes_adult_kidney_metrics_with_target.csv"
)

df = pd.read_csv(DATA_PATH)

CATEGORICAL_VARIABLES = [
    "RIDRETH1",
    "DIQ010",
    "BPQ020",
    "BPQ080",
    "BPQ101D"
]

print("=" * 65)
print("CATEGORICAL VARIABLE SPECIAL CODE VERIFICATION")
print("=" * 65)

for column in CATEGORICAL_VARIABLES:

    print(f"\nVARIABLE: {column}")
    print("-" * 50)

    print("Value counts:")

    counts = df[column].value_counts(dropna=False).sort_index()

    print(counts.to_string())

    print("\nMissing percentage:")

    missing_percentage = df[column].isna().mean() * 100

    print(f"{missing_percentage:.2f}%")

print("\n" + "=" * 65)
print("VERIFICATION COMPLETED")
print("=" * 65)