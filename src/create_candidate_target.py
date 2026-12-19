
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_PATH = (
    PROJECT_ROOT / "data" / "processed"
    / "nhanes_adult_kidney_metrics.csv"
)

df = pd.read_csv(DATA_PATH)

# Candidate laboratory-pattern classification
df["CKD_Pattern"] = (
    (df["eGFR"] < 60) |
    (df["URDACT"] >= 30)
).astype(int)

df["CKD_Pattern_Label"] = df["CKD_Pattern"].map({
    0: "No abnormal marker",
    1: "At least one abnormal marker"
})

print("=" * 60)
print("CANDIDATE TARGET DISTRIBUTION")
print("=" * 60)

print("\nClass counts:")
print(df["CKD_Pattern_Label"].value_counts())

print("\nClass percentages:")
print(
    df["CKD_Pattern_Label"]
    .value_counts(normalize=True)
    .mul(100)
    .round(2)
)

print("\nTarget definition:")
print("1 = eGFR < 60 OR ACR >= 30 mg/g")
print("0 = Neither marker is abnormal")
OUTPUT_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "nhanes_adult_kidney_metrics_with_target.csv"
)

df.to_csv(OUTPUT_PATH, index=False)

print(f"\nTarget dataset saved: {OUTPUT_PATH}")
print("\nTotal participants:", len(df))
print("\nANALYSIS COMPLETED")

