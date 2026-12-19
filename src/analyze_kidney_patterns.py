
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_PATH = (
    PROJECT_ROOT / "data" / "processed"
    / "nhanes_adult_kidney_metrics.csv"
)

df = pd.read_csv(DATA_PATH)

# Combined ACR and eGFR category analysis
pattern_table = pd.crosstab(
    df["GFR_Category"],
    df["ACR_Category"],
    margins=True
)

print("=" * 60)
print("COMBINED KIDNEY PATTERN ANALYSIS")
print("=" * 60)

print("\n1. eGFR AND ACR CROSS-TABULATION")
print(pattern_table)

# Participants with reduced eGFR
reduced_egfr = df["eGFR"] < 60

# Participants with elevated ACR
elevated_acr = df["URDACT"] >= 30

# Combined laboratory markers
print("\n2. LABORATORY MARKER COUNTS")
print("-" * 60)

print(f"eGFR below 60: {reduced_egfr.sum()}")
print(f"ACR 30 or above: {elevated_acr.sum()}")

print(
    "Both markers present: "
    f"{(reduced_egfr & elevated_acr).sum()}"
)

print(
    "At least one marker present: "
    f"{(reduced_egfr | elevated_acr).sum()}"
)

print("\nANALYSIS COMPLETED")
