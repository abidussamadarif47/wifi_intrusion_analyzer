import pandas as pd
import os

def parse_log(file_path):
    """
    Parse CSV log file into list of dictionaries.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Log file not found: {file_path}")

    if file_path.lower().endswith(".csv"):
        df = pd.read_csv(file_path)
        records = df.to_dict(orient="records")
        print(f"Parsed {len(records)} records from '{file_path}'")
        if records:
            print("First 5 records:", records[:5])
        return records
    else:
        raise ValueError("Unsupported log format. Use .csv")
