
from pathlib import Path
import pandas as pd

# Project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Original NHANES datasets folder
RAW_DIR = PROJECT_DIR / "data" / "raw" / "2021-2023"

# Variables to verify
files_to_check = {
    "DEMO_L.xpt": [
        "RIDAGEYR",
        "WTMEC2YR",
        "WTPH2YR",
        "INDFMPIR",
        "RIDAGEMN",
        "RIDEXAGM"
    ],

    "ALB_CR_L.xpt": [
        "URDACT",
        "URDUMALC",
        "URDUCRLC"
    ],

    "KIQ_U_L.xpt": [
        "KIQ481"
    ],

    "BIOPRO_L.xpt": [
        "LBDSGTLC",
        "LBDSTBLC"
    ]
}

print("\nSAS VALUE VERIFICATION")
print("=" * 60)

for filename, variables in files_to_check.items():

    file_path = RAW_DIR / filename

    print("\n" + "=" * 60)
    print(f"FILE: {filename}")
    print("=" * 60)

    if not file_path.exists():
        print("ERROR: File not found!")
        continue

    # Read original XPT file
    df = pd.read_sas(file_path, format="xport")

    print(f"Dataset shape: {df.shape}")

    for column in variables:

        if column not in df.columns:
            print(f"\n{column}: NOT FOUND")
            continue

        series = df[column]

        tiny_count = (
            (series > 0) & (series < 1e-70)
        ).sum()

        print("\n" + "-" * 40)
        print(f"Variable: {column}")
        print(f"Total rows: {len(series)}")
        print(f"Missing values: {series.isna().sum()}")
        print(f"Tiny values: {tiny_count}")
        print(f"Exact zero values: {(series == 0).sum()}")

        print("\nMost common values:")
        print(series.value_counts(dropna=False).head(8))

print("\n" + "=" * 60)
print("VERIFICATION COMPLETED")
print("=" * 60)


