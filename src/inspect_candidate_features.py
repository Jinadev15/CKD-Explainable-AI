
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_PATH = (
    PROJECT_ROOT / "data" / "processed"
    / "nhanes_adult_kidney_metrics.csv"
)

df = pd.read_csv(DATA_PATH)

categorical_variables = [
    "RIDRETH1",
    "DIQ010",
    "DIQ050",
    "DIQ070",
    "BPQ020",
    "BPQ030",
    "BPQ150",
    "BPQ080",
    "BPQ101D",
]

continuous_variables = [
    "INDFMPIR",
    "BMXBMI",
    "BMXWT",
    "BMXHT",
    "BMXWAIST",
]

print("=" * 60)
print("CATEGORICAL VARIABLE RESPONSES")
print("=" * 60)

for col in categorical_variables:
    if col in df.columns:
        print(f"\n{col}")
        print(df[col].value_counts(dropna=False).sort_index())

print("\n" + "=" * 60)
print("CONTINUOUS VARIABLE SUMMARY")
print("=" * 60)

available = [
    col for col in continuous_variables
    if col in df.columns
]

print(df[available].describe().round(2))

print("\nINSPECTION COMPLETED")

