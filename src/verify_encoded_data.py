
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]

ORIGINAL_DIR = PROJECT_ROOT / "data" / "processed" / "splits"
ENCODED_DIR = PROJECT_ROOT / "data" / "processed" / "encoded_splits"

FILES = {
    "Training": ("train.csv", "train_encoded.csv"),
    "Validation": ("validation.csv", "validation_encoded.csv"),
    "Test": ("test.csv", "test_encoded.csv")
}

BINARY_COLUMNS = [
    "BPQ020",
    "BPQ080",
    "BPQ101D"
]

ONE_HOT_GROUPS = {
    "RIDRETH1": [f"RIDRETH1_{i}" for i in range(1, 6)],
    "DIQ010": [f"DIQ010_{i}" for i in range(1, 4)]
}

TARGET = "CKD_Pattern"

print("=" * 65)
print("ENCODED DATASET VERIFICATION")
print("=" * 65)

all_passed = True

for name, (original_file, encoded_file) in FILES.items():

    original_df = pd.read_csv(ORIGINAL_DIR / original_file)
    encoded_df = pd.read_csv(ENCODED_DIR / encoded_file)

    print(f"\n{name.upper()} DATASET")
    print("-" * 55)

    # 1. Row count verification
    row_check = len(original_df) == len(encoded_df)
    print("Original rows:", len(original_df))
    print("Encoded rows:", len(encoded_df))
    print("Row count unchanged:", row_check)

    # 2. Missing value verification
    missing_count = int(encoded_df.isna().sum().sum())
    missing_check = missing_count == 0

    print("Remaining missing values:", missing_count)

    # 3. Target verification
    target_check = original_df[TARGET].equals(encoded_df[TARGET])

    print("Target labels unchanged:", target_check)

    # 4. Binary column verification
    binary_check = True

    print("\nBinary column checks:")

    for column in BINARY_COLUMNS:

        values = sorted(encoded_df[column].dropna().unique())
        valid = all(value in [0, 1] for value in values)

        print(f"{column}: {values} | Valid: {valid}")

        if not valid:
            binary_check = False

    # 5. One-hot column verification
    one_hot_check = True

    print("\nOne-hot encoding checks:")

    for group_name, columns in ONE_HOT_GROUPS.items():

        valid_values = encoded_df[columns].isin([0, 1]).all().all()
        row_sums = encoded_df[columns].sum(axis=1)
        exactly_one = row_sums.eq(1).all()

        valid = valid_values and exactly_one

        print(f"{group_name}:")
        print("  Values restricted to 0/1:", valid_values)
        print("  Exactly one active category per row:", exactly_one)

        if not valid:
            one_hot_check = False

    # 6. Final dataset status
    passed = (
        row_check
        and missing_check
        and target_check
        and binary_check
        and one_hot_check
    )

    print("\nDataset verification:", "PASSED" if passed else "FAILED")

    if not passed:
        all_passed = False

print("\n" + "=" * 65)
print("FINAL VERIFICATION RESULT")
print("=" * 65)

if all_passed:
    print("ALL CHECKS PASSED")
else:
    print("SOME CHECKS FAILED")

