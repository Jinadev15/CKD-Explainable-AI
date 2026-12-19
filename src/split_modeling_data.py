

from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]

INPUT_PATH = (
    PROJECT_ROOT / "data" / "processed"
    / "ckd_modeling_dataset_cleaned.csv"
)

OUTPUT_DIR = PROJECT_ROOT / "data" / "processed" / "splits"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

TARGET = "CKD_Pattern"
RANDOM_STATE = 42

# 1. Load dataset
df = pd.read_csv(INPUT_PATH)

print("=" * 60)
print("DATASET SPLITTING")
print("=" * 60)

print("\nOriginal dataset:", df.shape)

# 2. Create separate groups
train_parts = []
val_parts = []
test_parts = []

# 3. Split each target class separately
for class_value, group in df.groupby(TARGET):

    group = group.sample(
        frac=1,
        random_state=RANDOM_STATE
    )

    total = len(group)

    train_count = round(total * 0.70)

    remaining = total - train_count
    val_count = round(remaining * 0.50)

    train_parts.append(group.iloc[:train_count])
    val_parts.append(
        group.iloc[train_count:train_count + val_count]
    )
    test_parts.append(
        group.iloc[train_count + val_count:]
    )

# 4. Combine the groups
train_df = pd.concat(train_parts).sample(
    frac=1, random_state=RANDOM_STATE
)

val_df = pd.concat(val_parts).sample(
    frac=1, random_state=RANDOM_STATE
)

test_df = pd.concat(test_parts).sample(
    frac=1, random_state=RANDOM_STATE
)

# 5. Save datasets
train_df.to_csv(OUTPUT_DIR / "train.csv", index=False)
val_df.to_csv(OUTPUT_DIR / "validation.csv", index=False)
test_df.to_csv(OUTPUT_DIR / "test.csv", index=False)

# 6. Display results
print("\nSPLIT RESULTS")

for name, dataset in [
    ("Training", train_df),
    ("Validation", val_df),
    ("Test", test_df)
]:
    print(f"\n{name}:")
    print("Shape:", dataset.shape)
    print(dataset[TARGET].value_counts())
    print("Class percentages:")
    print(
        (dataset[TARGET].value_counts(normalize=True) * 100)
        .round(2)
    )

print("\nAll datasets saved successfully.")
print("Output folder:", OUTPUT_DIR)
