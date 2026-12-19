
from pathlib import Path
import numpy as np
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_PATH = (
    PROJECT_ROOT / "data" / "processed"
    / "nhanes_2021_2023_cleaned.csv"
)

OUTPUT_PATH = (
    PROJECT_ROOT / "data" / "processed"
    / "nhanes_adult_kidney_metrics.csv"
)

df = pd.read_csv(DATA_PATH)

# Keep adults with both ACR and serum creatinine
adult = df[
    (df["RIDAGEYR"] >= 18)
    & df["URDACT"].notna()
    & df["LBXSCR"].notna()
].copy()

# Validate required values
adult = adult[
    (adult["LBXSCR"] > 0)
    & (adult["URDACT"] >= 0)
    & adult["RIAGENDR"].isin([1, 2])
].copy()

# 2021 CKD-EPI creatinine equation
# NHANES sex codes: 1 = Male, 2 = Female

female = adult["RIAGENDR"] == 2

kappa = np.where(female, 0.7, 0.9)
alpha = np.where(female, -0.241, -0.302)

scr_ratio = adult["LBXSCR"] / kappa

adult["eGFR"] = (
    142
    * np.minimum(scr_ratio, 1) ** alpha
    * np.maximum(scr_ratio, 1) ** (-1.200)
    * (0.9938 ** adult["RIDAGEYR"])
    * np.where(female, 1.012, 1.0)
)

# ACR categories (mg/g)
adult["ACR_Category"] = pd.cut(
    adult["URDACT"],
    bins=[-np.inf, 30, 300, np.inf],
    labels=["A1", "A2", "A3"],
    right=False
)

# eGFR categories
adult["GFR_Category"] = pd.cut(
    adult["eGFR"],
    bins=[-np.inf, 15, 30, 45, 60, 90, np.inf],
    labels=["G5", "G4", "G3b", "G3a", "G2", "G1"],
    right=False
)

# Save separate analysis dataset
adult.to_csv(OUTPUT_PATH, index=False)

print("=" * 55)
print("ADULT KIDNEY METRICS")
print("=" * 55)

print(f"Participants analysed: {len(adult)}")

print("\nACR CATEGORY COUNTS")
print(adult["ACR_Category"].value_counts().sort_index())

print("\neGFR CATEGORY COUNTS")
print(adult["GFR_Category"].value_counts().sort_index())

print("\nDESCRIPTIVE STATISTICS")
print(adult[["eGFR", "URDACT"]].describe())

print("\nSaved to:")
print(OUTPUT_PATH)
