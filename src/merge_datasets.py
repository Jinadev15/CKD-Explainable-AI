
from pathlib import Path
import pandas as pd

# Project directories
PROJECT_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_DIR / "data" / "raw" / "2021-2023"
OUTPUT_DIR = PROJECT_DIR / "data" / "processed"

# Create processed-data folder
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# NHANES dataset files
dataset_files = [
    "DEMO_L.xpt",
    "ALB_CR_L.xpt",
    "BIOPRO_L.xpt",
    "BMX_L.xpt",
    "BPQ_L.xpt",
    "DIQ_L.xpt",
    "KIQ_U_L.xpt",
]

# Read and merge datasets using participant ID
merged_data = None

for filename in dataset_files:
    file_path = RAW_DIR / filename

    print(f"Reading {filename}...")

    data = pd.read_sas(file_path, format="xport")

    if merged_data is None:
        merged_data = data
    else:
        merged_data = merged_data.merge(
            data,
            on="SEQN",
            how="outer",
            validate="one_to_one"
        )

# Save integrated dataset
output_file = OUTPUT_DIR / "nhanes_2021_2023_merged.csv"
merged_data.to_csv(output_file, index=False)

print("\nDataset integration completed!")
print("Final shape:", merged_data.shape)
print("Unique participants:", merged_data["SEQN"].nunique())
print("Saved to:", output_file)
