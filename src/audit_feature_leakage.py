from pathlib import Path
import pandas as pd

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "nhanes_adult_kidney_metrics_with_target.csv"
)

REPORT_PATH = (
    PROJECT_ROOT
    / "reports"
    / "feature_leakage_audit.txt"
)

# Candidate predictors
SELECTED_FEATURES = [
    "RIDRETH1",
    "DIQ010",
    "BPQ020",
    "BPQ080",
    "BPQ101D",
    "INDFMPIR",
    "BMXBMI",
    "BMXWAIST",
]

# Variables directly involved in target construction
LEAKAGE_VARIABLES = [
    "eGFR",
    "URDACT",
    "URXUMA",
    "URXUCR",
    "LBXSCR",
    "CKD_Pattern",
]

# Age and sex are excluded from the initial model
ADDITIONAL_EXCLUSIONS = [
    "RIDAGEYR",
    "RIAGENDR",
]

def main():

    df = pd.read_csv(DATA_PATH)

    lines = []

    lines.append("=" * 60)
    lines.append("FEATURE LEAKAGE AUDIT")
    lines.append("=" * 60)

    lines.append(f"\nDataset shape: {df.shape}")

    # Check target
    lines.append("\nTARGET CHECK")
    lines.append("-" * 40)

    if "CKD_Pattern" in df.columns:
        lines.append("CKD_Pattern: AVAILABLE")
        lines.append(str(df["CKD_Pattern"].value_counts().sort_index()))
    else:
        lines.append("ERROR: CKD_Pattern not found")

    # Check selected predictors
    lines.append("\nSELECTED FEATURE CHECK")
    lines.append("-" * 40)

    missing_features = [
        col for col in SELECTED_FEATURES
        if col not in df.columns
    ]

    for col in SELECTED_FEATURES:
        if col in df.columns:
            missing_pct = df[col].isna().mean() * 100
            lines.append(
                f"{col}: AVAILABLE | Missing: {missing_pct:.2f}%"
            )
        else:
            lines.append(f"{col}: NOT FOUND")

    # Leakage audit
    lines.append("\nDIRECT TARGET LEAKAGE CHECK")
    lines.append("-" * 40)

    leakage_found = [
        col for col in SELECTED_FEATURES
        if col in LEAKAGE_VARIABLES
    ]

    if leakage_found:
        lines.append(f"WARNING: Leakage variables found: {leakage_found}")
    else:
        lines.append("PASS: No direct target-construction variables selected")

    # Additional exclusions
    lines.append("\nADDITIONAL EXCLUSIONS")
    lines.append("-" * 40)

    for col in ADDITIONAL_EXCLUSIONS:
        lines.append(f"{col}: Excluded from initial predictor set")

    # Final status
    lines.append("\nAUDIT SUMMARY")
    lines.append("-" * 40)

    if missing_features:
        lines.append(f"Missing predictors: {missing_features}")
    elif leakage_found:
        lines.append("STATUS: REVIEW REQUIRED")
    else:
        lines.append("STATUS: INITIAL DIRECT LEAKAGE CHECK PASSED")

    lines.append(
        "\nNote: This is an initial direct leakage audit. "
        "Indirect associations and target-definition bias "
        "require further scientific assessment."
    )

    report = "\n".join(lines)

    print(report)

    REPORT_PATH.write_text(report, encoding="utf-8")

    print(f"\nReport saved: {REPORT_PATH}")


if __name__ == "__main__":
    main()