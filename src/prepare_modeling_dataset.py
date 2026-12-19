
from pathlib import Path
import pandas as pd

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[1]

INPUT_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "nhanes_adult_kidney_metrics_with_target.csv"
)

OUTPUT_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "ckd_modeling_dataset.csv"
)

# Selected candidate predictors
CATEGORICAL_FEATURES = [
    "RIDRETH1",
    "DIQ010",
    "BPQ020",
    "BPQ080",
    "BPQ101D",
]

CONTINUOUS_FEATURES = [
    "INDFMPIR",
    "BMXBMI",
    "BMXWAIST",
]

TARGET = "CKD_Pattern"

def main():

    df = pd.read_csv(INPUT_PATH)

    selected_columns = (
        CATEGORICAL_FEATURES
        + CONTINUOUS_FEATURES
        + [TARGET]
    )

    # Verify required columns
    missing_columns = [
        col for col in selected_columns
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Required columns missing: {missing_columns}"
        )

    # Create separate modelling dataset
    model_df = df[selected_columns].copy()

    # Dataset summary
    print("=" * 60)
    print("CKD MODELLING DATASET PREPARATION")
    print("=" * 60)

    print("\nDataset shape:", model_df.shape)

    print("\nTarget distribution:")
    print(model_df[TARGET].value_counts().sort_index())

    print("\nMissing values:")
    print(model_df.isnull().sum())

    print("\nDuplicate rows:", model_df.duplicated().sum())

    # Save separate dataset
    model_df.to_csv(OUTPUT_PATH, index=False)

    print("\nDataset saved:", OUTPUT_PATH)
    print("\nPREPARATION COMPLETED")


if __name__ == "__main__":
    main()