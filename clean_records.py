"""
Swynex Technologies - Data Analyst Internship
Task 01: Clean Transaction Records

Run:
    python clean_records.py retail-sales-raw.csv

The script writes:
    clean-retail-sales.csv
    quarantined-records.csv
    quality-log.csv

The original input file is never changed.
"""
import sys
from pathlib import Path
import pandas as pd
import numpy as np

REQUIRED_COLUMNS = [
    "order_id", "date", "region", "category",
    "quantity", "unit_price", "unit_cost", "returned"
]

def main():
    if len(sys.argv) < 2:
        raise SystemExit("Please provide the input CSV path. Example: python clean_records.py retail-sales-raw.csv")

    input_path = Path(sys.argv[1])
    if not input_path.exists():
        raise FileNotFoundError(f"Input file not found: {input_path}")

    df = pd.read_csv(input_path)
    missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing:
        raise ValueError(f"Required column(s) missing: {', '.join(missing)}")

    input_rows = len(df)
    duplicates = df.duplicated(keep="first")
    duplicate_count = int(duplicates.sum())
    df = df.loc[~duplicates].copy()

    parsed_dates = pd.to_datetime(df["date"], format="%Y-%m-%d", errors="coerce")
    invalid_dates = parsed_dates.isna()
    missing_prices = df["unit_price"].isna()
    quarantine_mask = invalid_dates | missing_prices

    quarantine = df.loc[quarantine_mask].copy()
    quarantine["quarantine_reason"] = [
        "; ".join(
            reason for condition, reason in [
                (pd.isna(parsed_dates.loc[idx]), "Invalid date"),
                (pd.isna(row["unit_price"]), "Missing unit_price")
            ] if condition
        )
        for idx, row in quarantine.iterrows()
    ]

    clean = df.loc[~quarantine_mask].copy()
    clean["date"] = parsed_dates.loc[~quarantine_mask].dt.strftime("%Y-%m-%d")
    clean["category"] = clean["category"].astype("string").str.strip()
    clean["sales_amount"] = np.where(
        clean["returned"].eq(0),
        clean["quantity"] * clean["unit_price"],
        0.0
    ).round(2)

    clean.to_csv("clean-retail-sales.csv", index=False)
    quarantine.to_csv("quarantined-records.csv", index=False)

    unique_quarantined = int(quarantine_mask.sum())
    quality = [
        ("Input rows", input_rows, "Rows read from the original CSV."),
        ("Exact duplicate rows removed", duplicate_count, "Kept the first copy."),
        ("Rows after exact duplicate removal", len(df), "Distinct rows remaining."),
        ("Invalid-date rows after deduplication", int(invalid_dates.sum()), "Strict YYYY-MM-DD parsing."),
        ("Missing unit_price rows after deduplication", int(missing_prices.sum()), "Blank unit_price values."),
        ("Rows with both issues", int((invalid_dates & missing_prices).sum()), "Counted once in quarantine total."),
        ("Unique quarantined rows", unique_quarantined, "Invalid date and/or missing unit_price."),
        ("Accepted rows", len(clean), "Rows in clean output.")
    ]
    pd.DataFrame(quality, columns=["check", "result", "notes"]).to_csv("quality-log.csv", index=False)
    print(f"Finished. Input: {input_rows}; duplicates removed: {duplicate_count}; quarantined: {unique_quarantined}; clean rows: {len(clean)}.")

if __name__ == "__main__":
    main()
