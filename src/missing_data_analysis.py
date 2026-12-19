
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = (
    PROJECT_DIR
    / "data"
    / "processed"
    / "nhanes_2021_2023_cleaned.csv"
)

REPORT_FILE = (
    PROJECT_DIR
    / "reports"
    / "missing_data_report.csv"
)

print("=" * 60)
print("NHANES MISSING DATA ANALYSIS")
print("=" * 60)

df = pd.read_csv(DATA_FILE)

# Calculate missing values for every column
missing_count = df.isnull().sum()

missing_percentage = (
    missing_count / len(df) * 100
)

# Create analysis report
report = pd.DataFrame({
    "Variable": df.columns,
    "Missing_Count": missing_count.values,
    "Missing_Percentage": missing_percentage.values
})

# Sort by highest missing percentage
report = report.sort_values(
    by="Missing_Percentage",
    ascending=False
)

# Save report
report.to_csv(REPORT_FILE, index=False)

print("\nDataset shape:", df.shape)

print("\nTop 20 variables with highest missing values:")
print(report.head(20).to_string(index=False))

print("\nMissing data categories:")

print(
    "No missing values:",
    (report["Missing_Percentage"] == 0).sum()
)

print(
    "Below 30% missing:",
    (
        (report["Missing_Percentage"] > 0)
        & (report["Missing_Percentage"] < 30)
    ).sum()
)

print(
    "30% to 60% missing:",
    (
        (report["Missing_Percentage"] >= 30)
        & (report["Missing_Percentage"] <= 60)
    ).sum()
)

print(
    "Above 60% missing:",
    (report["Missing_Percentage"] > 60).sum()
)

print("\nReport saved at:")
print(REPORT_FILE)

print("\nMISSING DATA ANALYSIS COMPLETED")
