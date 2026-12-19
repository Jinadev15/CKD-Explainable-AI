
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]

ORIGINAL_DIR = PROJECT_ROOT / "data" / "processed" / "splits"
IMPUTED_DIR = PROJECT_ROOT / "data" / "processed" / "imputed_splits"

FILES = {
    "Training": ("train.csv", "train_imputed.csv"),
    "Validation": ("validation.csv", "validation_imputed.csv"),
    "Test": ("test.csv", "test_imputed.csv")
}

TARGET = "CKD_Pattern"

print("=" * 65)
print("IMPUTED DATASET VERIFICATION")
print("=" * 65)

all_passed = True

for name, (original_file, imputed_file) in FILES.items():

    original_df = pd.read_csv(ORIGINAL_DIR / original_file)
    imputed_df = pd.read_csv(IMPUTED_DIR / imputed_file)

    print(f"\n{name.upper()} DATASET")
    print("-" * 50)

    # 1. Check dataset shape
    print("Original shape:", original_df.shape)
    print("Imputed shape:", imputed_df.shape)

    shape_check = original_df.shape == imputed_df.shape
    print("Shape unchanged:", shape_check)

    # 2. Check missing values
    missing_count = int(imputed_df.isna().sum().sum())
    print("Remaining missing values:", missing_count)

    missing_check = missing_count == 0

    # 3. Check target distribution
    original_distribution = original_df[TARGET].value_counts().sort_index()
    imputed_distribution = imputed_df[TARGET].value_counts().sort_index()

    print("\nOriginal target distribution:")
    print(original_distribution)

    print("\nImputed target distribution:")
    print(imputed_distribution)

    target_check = original_distribution.equals(imputed_distribution)
    print("Target distribution unchanged:", target_check)

    # 4. Final status
    passed = shape_check and missing_check and target_check

    print("\nVerification status:", "PASSED" if passed else "FAILED")

    if not passed:
        all_passed = False

print("\n" + "=" * 65)
print("FINAL VERIFICATION RESULT")
print("=" * 65)

if all_passed:
    print("ALL CHECKS PASSED")
    print("Imputed datasets are ready for the next preprocessing step.")
else:
    print("SOME CHECKS FAILED")
    print("Please inspect the results before proceeding.")
