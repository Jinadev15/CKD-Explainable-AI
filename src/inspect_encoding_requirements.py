
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_DIR = PROJECT_ROOT / "data" / "processed" / "imputed_splits"

train_df = pd.read_csv(DATA_DIR / "train_imputed.csv")

CATEGORICAL_COLUMNS = [
    "RIDRETH1",
    "DIQ010",
    "BPQ020",
    "BPQ080",
    "BPQ101D"
]

print("=" * 65)
print("CATEGORICAL ENCODING REQUIREMENTS")
print("=" * 65)

for column in CATEGORICAL_COLUMNS:

    print(f"\nVARIABLE: {column}")
    print("-" * 50)

    print("Data type:", train_df[column].dtype)
    print("Unique categories:", train_df[column].nunique())

    print("\nCategory frequencies:")
    print(train_df[column].value_counts().sort_index())

    print("\nCategory proportions (%):")
    print(
        (train_df[column].value_counts(normalize=True).sort_index() * 100)
        .round(2)
    )

print("\n" + "=" * 65)
print("INSPECTION COMPLETED")
print("=" * 65)
