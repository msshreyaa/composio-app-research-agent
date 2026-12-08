import pandas as pd
import os

files = [
    "research/filtered_fetch_results_with_text.csv",
    "research/manual_sources_fetch_results.csv",
    "research/alternative_sources_fetch_results.csv"
]

names = [
    "Binance", "Consensus", "Otter AI", "Paygent Connect",
    "PitchBook", "Salesforce", "Salesforce Commerce Cloud"
]

for file in files:
    print("\n---", file, "---")

    if os.path.exists(file):
        df = pd.read_csv(file)
        print("Columns:", df.columns.tolist())

        if "app_name" in df.columns:
            print(df[df["app_name"].isin(names)].to_string(index=False))
    else:
        print("File not found")
