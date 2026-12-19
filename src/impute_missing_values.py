
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]

SPLIT_DIR = PROJECT_ROOT / "data" / "processed" / "splits"

OUTPUT_DIR = (
    PROJECT_ROOT / "data" / "processed" / "imputed_splits"
)
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Variables to process
NUMERICAL_COLUMNS = [
    "INDFMPIR",
    "BMXBMI",
    "BMXWAIST"
]

CATEGORICAL_COLUMNS = [
    "RIDRETH1",
    "DIQ010",
    "BPQ020",
    "BPQ080",
    "BPQ101D"
]

TARGET = "CKD_Pattern"

print("=" * 65)
print("MISSING VALUE IMPUTATION")
print("=" * 65)

# 1. Load the three datasets
train_df = pd.read_csv(SPLIT_DIR / "train.csv")
val_df = pd.read_csv(SPLIT_DIR / "validation.csv")
test_df = pd.read_csv(SPLIT_DIR / "test.csv")

# 2. Calculate imputation values using TRAINING data only
imputation_values = {}

print("\nIMPUTATION VALUES FROM TRAINING DATA")
print("-" * 50)

for column in NUMERICAL_COLUMNS:
    value = train_df[column].median()
    imputation_values[column] = value
    print(f"{column} median: {value:.4f}")

for column in CATEGORICAL_COLUMNS:
    mode_values = train_df[column].mode()

    if mode_values.empty:
        raise ValueError(f"No valid values available for {column}")

    value = mode_values.iloc[0]
    imputation_values[column] = value
    print(f"{column} mode: {value}")

# 3. Apply the same values to all three datasets
datasets = {
    "Training": train_df,
    "Validation": val_df,
    "Test": test_df
}

for name, df in datasets.items():

    for column, value in imputation_values.items():
        df[column] = df[column].fillna(value)

    print(f"\n{name} dataset:")
    print("Remaining missing values:", int(df.isna().sum().sum()))

# 4. Save imputed datasets
train_df.to_csv(OUTPUT_DIR / "train_imputed.csv", index=False)
val_df.to_csv(OUTPUT_DIR / "validation_imputed.csv", index=False)
test_df.to_csv(OUTPUT_DIR / "test_imputed.csv", index=False)

# 5. Save the imputation values for documentation
pd.Series(imputation_values, name="Imputation_Value").to_csv(
    OUTPUT_DIR / "imputation_values.csv"
)

print("\n" + "=" * 65)
print("IMPUTATION COMPLETED")
print("=" * 65)

print("Saved location:", OUTPUT_DIR)
