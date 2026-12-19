from pathlib import Path
import pandas as pd

data_folder = Path("data/raw/2021-2023")

files = [
    "ALB_CR_L.xpt",
    "BIOPRO_L.xpt",
    "BMX_L.xpt",
    "BPQ_L.xpt",
    "DEMO_L.xpt",
    "DIQ_L.xpt",
    "KIQ_U_L.xpt"
]

for filename in files:
    file_path = data_folder / filename

    try:
        df = pd.read_sas(file_path, format="xport")

        print(f"\nSUCCESS: {filename}")
        print("Shape:", df.shape)
        print("Columns:", list(df.columns))

    except Exception as error:
        print(f"\nERROR: {filename}")
        print(error)



print("\n--- DATASET VALIDATION ---")

for filename in files:
    df = pd.read_sas(data_folder / filename, format="xport")

    print(f"\n{filename}")
    print("Rows:", len(df))
    print("Columns:", len(df.columns))
    print("SEQN available:", "SEQN" in df.columns)

    if "SEQN" in df.columns:
        print("Duplicate SEQN:", df["SEQN"].duplicated().sum())

    print("Total missing values:", df.isna().sum().sum())