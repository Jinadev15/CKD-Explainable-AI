
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]

SPLIT_DIR = (
    PROJECT_ROOT / "data" / "processed" / "splits"
)

DATASETS = {
    "Training": "train.csv",
    "Validation": "validation.csv",
    "Test": "test.csv"
}

print("=" * 65)
print("SPLIT DATASET MISSING VALUE INSPECTION")
print("=" * 65)

for name, filename in DATASETS.items():

    file_path = SPLIT_DIR / filename
    df = pd.read_csv(file_path)

    print(f"\n{name.upper()} DATASET")
    print("-" * 50)

    print("Shape:", df.shape)

    missing_counts = df.isna().sum()
    missing_percentage = df.isna().mean() * 100

    missing_summary = pd.DataFrame({
        "Missing_Count": missing_counts,
        "Missing_Percentage": missing_percentage.round(2)
    })

    missing_summary = missing_summary[
        missing_summary["Missing_Count"] > 0
    ]

    if missing_summary.empty:
        print("No missing values found.")
    else:
        print(missing_summary.to_string())

    print(
        "\nTotal missing cells:",
        int(df.isna().sum().sum())
    )

print("\n" + "=" * 65)
print("INSPECTION COMPLETED")
print("=" * 65)
