

from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]

INPUT_DIR = PROJECT_ROOT / "data" / "processed" / "encoded_splits"
OUTPUT_DIR = PROJECT_ROOT / "data" / "processed" / "scaled_splits"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

NUMERICAL_COLUMNS = [
    "INDFMPIR",
    "BMXBMI",
    "BMXWAIST"
]

FILES = {
    "Training": "train_encoded.csv",
    "Validation": "validation_encoded.csv",
    "Test": "test_encoded.csv"
}

print("=" * 65)
print("NUMERICAL FEATURE SCALING")
print("=" * 65)

# 1. Load datasets
datasets = {
    name: pd.read_csv(INPUT_DIR / filename)
    for name, filename in FILES.items()
}

train_df = datasets["Training"]

# 2. Calculate mean and standard deviation from training only
scaling_values = {}

print("\nSCALING PARAMETERS FROM TRAINING DATA")
print("-" * 50)

for column in NUMERICAL_COLUMNS:

    mean_value = train_df[column].mean()
    std_value = train_df[column].std(ddof=0)

    if std_value == 0:
        raise ValueError(f"Standard deviation is zero for {column}")

    scaling_values[column] = {
        "mean": mean_value,
        "std": std_value
    }

    print(f"\n{column}")
    print(f"Mean: {mean_value:.4f}")
    print(f"Standard deviation: {std_value:.4f}")

# 3. Apply the same scaling parameters to all datasets
for name, df in datasets.items():

    for column in NUMERICAL_COLUMNS:

        mean_value = scaling_values[column]["mean"]
        std_value = scaling_values[column]["std"]

        df[column] = (df[column] - mean_value) / std_value

    print(f"\n{name} dataset scaled successfully.")

# 4. Save scaled datasets
for name, df in datasets.items():

    filename = {
        "Training": "train_scaled.csv",
        "Validation": "validation_scaled.csv",
        "Test": "test_scaled.csv"
    }[name]

    df.to_csv(OUTPUT_DIR / filename, index=False)

# 5. Save scaling parameters for documentation and reproducibility
scaling_report = pd.DataFrame(scaling_values).T
scaling_report.to_csv(OUTPUT_DIR / "scaling_parameters.csv")

print("\n" + "=" * 65)
print("FEATURE SCALING COMPLETED")
print("=" * 65)

print("Saved location:", OUTPUT_DIR)
