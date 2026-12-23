from pathlib import Path
import pandas as pd


input_folder = Path("Cleaned_DataSet")
output_folder = Path("Parquet_Data")
output_folder.mkdir(exist_ok=True)

def billing_ingestion(file_path):
    print(f"Starting ingestion: {file_path.name}")

    df = pd.read_csv(file_path)

    print("Total Records:", len(df))
    print("Total Columns:", len(df.columns))

    output_file = output_folder / f"{file_path.stem}.parquet"

    df.to_parquet(output_file, index=False)

    print(f"Successfully saved: {output_file}")
    print("-----------------------------------")

for file_path in input_folder.glob("*Cleaned.csv"):
    billing_ingestion(file_path)

print("Billing Ingestion Pipeline Completed!")