
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]

ENCODED_DIR = PROJECT_ROOT / "data" / "processed" / "encoded_splits"
SCALED_DIR = PROJECT_ROOT / "data" / "processed" / "scaled_splits"

FILES = {
    "Training": ("train_encoded.csv", "train_scaled.csv"),
    "Validation": ("validation_encoded.csv", "validation_scaled.csv"),
    "Test": ("test_encoded.csv", "test_scaled.csv")
}

NUMERICAL_COLUMNS = [
    "INDFMPIR",
    "BMXBMI",
    "BMXWAIST"
]

BINARY_COLUMNS = [
    "BPQ020",
    "BPQ080",
    "BPQ101D"
]

ONE_HOT_COLUMNS = [
    "RIDRETH1_1",
    "RIDRETH1_2",
    "RIDRETH1_3",
    "RIDRETH1_4",
    "RIDRETH1_5",
    "DIQ010_1",
    "DIQ010_2",
    "DIQ010_3"
]

TARGET = "CKD_Pattern"

print("=" * 65)
print("SCALED DATASET VERIFICATION")
print("=" * 65)

all_passed = True

for name, (original_file, scaled_file) in FILES.items():

    original_df = pd.read_csv(ENCODED_DIR / original_file)
    scaled_df = pd.read_csv(SCALED_DIR / scaled_file)

    print(f"\n{name.upper()} DATASET")
    print("-" * 55)

    # 1. Shape verification
    shape_check = original_df.shape == scaled_df.shape

    print("Original shape:", original_df.shape)
    print("Scaled shape:", scaled_df.shape)
    print("Shape unchanged:", shape_check)

    # 2. Missing value verification
    missing_count = int(scaled_df.isna().sum().sum())
    missing_check = missing_count == 0

    print("Remaining missing values:", missing_count)

    # 3. Target verification
    target_check = original_df[TARGET].equals(scaled_df[TARGET])

    print("Target labels unchanged:", target_check)

    # 4. Binary and one-hot verification
    unchanged_columns = BINARY_COLUMNS + ONE_HOT_COLUMNS

    categorical_check = all(
        original_df[column].equals(scaled_df[column])
        for column in unchanged_columns
    )

    print("Binary and one-hot columns unchanged:", categorical_check)

    # 5. Numerical scaling verification
    numerical_check = True

    print("\nNumerical feature statistics:")

    for column in NUMERICAL_COLUMNS:

        mean_value = scaled_df[column].mean()
        std_value = scaled_df[column].std(ddof=0)

        mean_valid = abs(mean_value) < 1e-9
        std_valid = abs(std_value - 1) < 1e-9

        valid = mean_valid and std_valid

        print(f"\n{column}")
        print(f"Mean: {mean_value:.6f}")
        print(f"Standard deviation: {std_value:.6f}")
        print("Scaling valid:", valid)

        if name == "Training" and not valid:
            numerical_check = False

    # 6. Final status
    passed = (
        shape_check
        and missing_check
        and target_check
        and categorical_check
        and numerical_check
    )

    print("\nDataset verification:", "PASSED" if passed else "FAILED")

    if not passed:
        all_passed = False

print("\n" + "=" * 65)
print("FINAL VERIFICATION RESULT")
print("=" * 65)

if all_passed:
    print("ALL CHECKS PASSED")
    print("Scaled datasets are ready for model preparation.")
else:
    print("SOME CHECKS FAILED")
