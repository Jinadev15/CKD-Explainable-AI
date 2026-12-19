
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]

INPUT_DIR = PROJECT_ROOT / "data" / "processed" / "imputed_splits"
OUTPUT_DIR = PROJECT_ROOT / "data" / "processed" / "encoded_splits"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

TARGET = "CKD_Pattern"

# Nominal variables: One-Hot Encoding
ONE_HOT_COLUMNS = [
    "RIDRETH1",
    "DIQ010"
]

# Binary variables: Convert Yes/No into 1/0
BINARY_COLUMNS = [
    "BPQ020",
    "BPQ080",
    "BPQ101D"
]

print("=" * 65)
print("CATEGORICAL FEATURE ENCODING")
print("=" * 65)

# 1. Load datasets
train_df = pd.read_csv(INPUT_DIR / "train_imputed.csv")
val_df = pd.read_csv(INPUT_DIR / "validation_imputed.csv")
test_df = pd.read_csv(INPUT_DIR / "test_imputed.csv")

# 2. Define binary mappings
# NHANES: 1 = Yes, 2 = No
binary_mapping = {
    1: 1,
    2: 0
}

for column in BINARY_COLUMNS:
    for df in [train_df, val_df, test_df]:
        df[column] = df[column].map(binary_mapping)

# 3. Identify categories from training data only
category_levels = {}

for column in ONE_HOT_COLUMNS:
    category_levels[column] = sorted(train_df[column].dropna().unique())

print("\nTRAINING CATEGORIES")
print("-" * 50)

for column, categories in category_levels.items():
    print(f"{column}: {categories}")

# 4. One-Hot Encoding
def encode_dataset(df):

    encoded_df = df.copy()

    for column, categories in category_levels.items():

        for category in categories:
            new_column = f"{column}_{int(category)}"

            encoded_df[new_column] = (
                encoded_df[column] == category
            ).astype(int)

        encoded_df = encoded_df.drop(columns=[column])

    return encoded_df


train_encoded = encode_dataset(train_df)
val_encoded = encode_dataset(val_df)
test_encoded = encode_dataset(test_df)

# 5. Save encoded datasets
train_encoded.to_csv(OUTPUT_DIR / "train_encoded.csv", index=False)
val_encoded.to_csv(OUTPUT_DIR / "validation_encoded.csv", index=False)
test_encoded.to_csv(OUTPUT_DIR / "test_encoded.csv", index=False)

# 6. Display results
print("\nENCODING RESULTS")
print("-" * 50)

for name, df in {
    "Training": train_encoded,
    "Validation": val_encoded,
    "Test": test_encoded
}.items():

    print(f"\n{name} dataset shape: {df.shape}")
    print("Columns:", list(df.columns))
    print("Missing values:", int(df.isna().sum().sum()))

print("\n" + "=" * 65)
print("CATEGORICAL ENCODING COMPLETED")
print("=" * 65)

print("Saved location:", OUTPUT_DIR)
