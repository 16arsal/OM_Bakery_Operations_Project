"""Validate and clean bakery transaction data.

Run from the project root:
    python analysis/01_prepare_data.py
"""

from pathlib import Path

import numpy as np
import pandas as pd


ROOT_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT_DIR / "data"
OUTPUT_DIR = ROOT_DIR / "outputs"
RAW_FILE = DATA_DIR / "bakery_sales_raw.csv"
CLEANED_FILE = DATA_DIR / "bakery_sales_cleaned.csv"


ITEMS = [
    "Coffee",
    "Bread",
    "Pastry",
    "Cake",
    "Tea",
    "Sandwich",
    "Cookies",
    "Muffin",
    "Brownie",
    "Juice",
    "Croissant",
    "Toast",
]


def choose_item_for_hour(hour, rng):
    """Choose a plausible bakery item for fallback sample data only."""
    if 6 <= hour <= 10:
        weights = [0.27, 0.13, 0.10, 0.03, 0.13, 0.04, 0.04, 0.09, 0.03, 0.04, 0.06, 0.04]
    elif 11 <= hour <= 14:
        weights = [0.13, 0.07, 0.05, 0.04, 0.08, 0.30, 0.04, 0.04, 0.04, 0.14, 0.03, 0.04]
    else:
        weights = [0.16, 0.09, 0.09, 0.12, 0.16, 0.08, 0.10, 0.05, 0.08, 0.04, 0.02, 0.01]

    return rng.choice(ITEMS, p=np.array(weights) / np.sum(weights))


def create_sample_raw_data(raw_file):
    """Create fallback data only when the real raw CSV is unavailable."""
    rng = np.random.default_rng(seed=42)
    start_date = pd.Timestamp("2024-01-01")
    number_of_days = 31

    hours = np.arange(6, 21)
    hour_weights = np.array(
        [0.03, 0.08, 0.14, 0.15, 0.12, 0.06, 0.12, 0.12, 0.08, 0.04, 0.025, 0.025, 0.02, 0.015, 0.01]
    )
    hour_weights = hour_weights / hour_weights.sum()

    rows = []
    transaction_number = 100001

    for day_offset in range(number_of_days):
        current_date = start_date + pd.Timedelta(days=day_offset)
        is_weekend = current_date.weekday() >= 5
        base_orders = 305 if is_weekend else 240
        orders_today = max(160, int(rng.normal(base_orders, 25)))

        for _ in range(orders_today):
            hour = int(rng.choice(hours, p=hour_weights))
            minute = int(rng.integers(0, 60))
            second = int(rng.integers(0, 60))
            transaction_id = f"T{transaction_number}"
            transaction_number += 1

            item_count = int(rng.choice([1, 1, 1, 2, 2, 3], p=[0.38, 0.22, 0.12, 0.16, 0.08, 0.04]))

            for _ in range(item_count):
                rows.append(
                    {
                        "Date": current_date.strftime("%Y-%m-%d"),
                        "Time": f"{hour:02d}:{minute:02d}:{second:02d}",
                        "Transaction": transaction_id,
                        "Item": choose_item_for_hour(hour, rng),
                    }
                )

    sample_df = pd.DataFrame(rows)
    raw_file.parent.mkdir(parents=True, exist_ok=True)
    sample_df.to_csv(raw_file, index=False)
    print(f"Fallback sample raw data created at {raw_file}. Replace it with the Kaggle raw file for final results.")


def normalize_column_name(column_name):
    """Normalize a column name so common spelling/case variants can be matched."""
    return "".join(character for character in str(column_name).lower() if character.isalnum())


def find_column(df, possible_names, required=True):
    """Return the first matching column from a list of possible names."""
    normalized_columns = {normalize_column_name(column): column for column in df.columns}

    for possible_name in possible_names:
        normalized_name = normalize_column_name(possible_name)
        if normalized_name in normalized_columns:
            return normalized_columns[normalized_name]

    if required:
        raise ValueError(
            "Missing required column. Expected one of: "
            + ", ".join(possible_names)
            + f". Available columns: {', '.join(df.columns)}"
        )
    return None


def classify_period_of_day(hour):
    """Classify each hour into operational demand periods."""
    if 0 <= hour <= 6:
        return "Early Morning"
    if 7 <= hour <= 10:
        return "Morning Peak"
    if hour == 11:
        return "Midday"
    if 12 <= hour <= 14:
        return "Lunch Peak"
    if 15 <= hour <= 17:
        return "Afternoon"
    if 18 <= hour <= 21:
        return "Evening"
    return "Night"


def safe_date_range(series):
    parsed = pd.to_datetime(series, errors="coerce")
    parsed = parsed.dropna()
    if parsed.empty:
        return "", ""
    return parsed.min().date().isoformat(), parsed.max().date().isoformat()


def safe_time_range(series):
    parsed = pd.to_datetime(series.astype(str), format="%H:%M:%S", errors="coerce")
    parsed = parsed.dropna()
    if parsed.empty:
        return "", ""
    return parsed.dt.time.min().isoformat(), parsed.dt.time.max().isoformat()


def write_raw_validation_outputs(raw_df, date_col, time_col, transaction_col, item_col):
    """Save raw-data inspection files for the report appendix."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    raw_for_missing = raw_df.replace(r"^\s*$", pd.NA, regex=True)
    missing_counts = raw_for_missing.isna().sum().reset_index()
    missing_counts.columns = ["column", "missing_value_count"]

    start_date, end_date = safe_date_range(raw_df[date_col]) if date_col else ("", "")
    start_time, end_time = safe_time_range(raw_df[time_col]) if time_col else ("", "")

    profile_rows = [
        {"metric": "raw_row_count", "value": len(raw_df)},
        {"metric": "raw_column_names", "value": ", ".join(raw_df.columns)},
        {"metric": "duplicate_row_count", "value": int(raw_df.duplicated().sum())},
        {
            "metric": "unique_transactions",
            "value": int(raw_for_missing[transaction_col].nunique(dropna=True)) if transaction_col else "Not available",
        },
        {"metric": "unique_items", "value": int(raw_for_missing[item_col].nunique(dropna=True)) if item_col else ""},
        {"metric": "date_range", "value": f"{start_date} to {end_date}" if start_date else ""},
        {"metric": "time_range", "value": f"{start_time} to {end_time}" if start_time else ""},
    ]
    profile = pd.DataFrame(profile_rows)

    raw_df.head(5).to_csv(OUTPUT_DIR / "raw_first_5_rows.csv", index=False)
    missing_counts.to_csv(OUTPUT_DIR / "raw_missing_values_by_column.csv", index=False)
    profile.to_csv(OUTPUT_DIR / "raw_data_profile.csv", index=False)

    inspection_lines = [
        "Raw Dataset Validation",
        "======================",
        f"Raw row count: {len(raw_df):,}",
        f"Raw column names: {', '.join(raw_df.columns)}",
        "",
        "First 5 rows:",
        raw_df.head(5).to_string(index=False),
        "",
        "Missing value count by column:",
        missing_counts.to_string(index=False),
        "",
        f"Duplicate row count: {int(raw_df.duplicated().sum()):,}",
        f"Number of unique transactions: {profile_rows[3]['value']}",
        f"Number of unique items: {profile_rows[4]['value']}",
        f"Date range: {profile_rows[5]['value']}",
        f"Time range: {profile_rows[6]['value']}",
    ]
    (OUTPUT_DIR / "raw_data_validation.txt").write_text("\n".join(inspection_lines), encoding="utf-8")

    print("\n".join(inspection_lines))


def main():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    generated_sample_data = False
    if not RAW_FILE.exists():
        create_sample_raw_data(RAW_FILE)
        generated_sample_data = True

    raw_df = pd.read_csv(RAW_FILE, dtype=str)

    date_col = find_column(raw_df, ["Date", "date", "DATE"])
    time_col = find_column(raw_df, ["Time", "time", "TIME"])
    transaction_col = find_column(
        raw_df,
        ["Transaction", "TransactionNo", "Transaction ID", "transaction_id", "TransactionNo"],
        required=False,
    )
    item_col = find_column(raw_df, ["Item", "item", "Items", "ITEM"])

    write_raw_validation_outputs(raw_df, date_col, time_col, transaction_col, item_col)

    working = raw_df.copy()
    working = working.replace(r"^\s*$", pd.NA, regex=True)
    working["_original_row_number"] = working.index + 1

    required_subset = [date_col, time_col, item_col]
    missing_required_mask = working[required_subset].isna().any(axis=1)
    missing_values_removed = int(missing_required_mask.sum())
    working = working.loc[~missing_required_mask].copy()

    cleaned_df = pd.DataFrame()
    cleaned_df["original_date"] = working[date_col].astype(str).str.strip()
    cleaned_df["original_time"] = working[time_col].astype(str).str.strip()

    if transaction_col:
        cleaned_df["transaction_id"] = working[transaction_col].astype(str).str.strip()
        cleaned_df.loc[cleaned_df["transaction_id"].isin(["", "nan", "NaN", "None"]), "transaction_id"] = pd.NA
        generated_ids = "GEN-" + working["_original_row_number"].astype(int).astype(str).str.zfill(8)
        cleaned_df["transaction_id"] = cleaned_df["transaction_id"].fillna(generated_ids)
    else:
        cleaned_df["transaction_id"] = "GEN-" + working["_original_row_number"].astype(int).astype(str).str.zfill(8)

    cleaned_df["item"] = working[item_col].astype(str).str.strip().str.title()
    invalid_item_mask = cleaned_df["item"].str.upper().isin(["NONE", "UNKNOWN", "NAN", "NULL"])
    invalid_item_rows_removed = int(invalid_item_mask.sum())
    cleaned_df = cleaned_df.loc[~invalid_item_mask].copy()

    cleaned_df["datetime"] = pd.to_datetime(
        cleaned_df["original_date"] + " " + cleaned_df["original_time"],
        errors="coerce",
    )
    invalid_datetime_rows_removed = int(cleaned_df["datetime"].isna().sum())
    cleaned_df = cleaned_df.dropna(subset=["datetime"]).copy()

    cleaned_df["date"] = cleaned_df["datetime"].dt.date.astype(str)
    cleaned_df["time"] = cleaned_df["datetime"].dt.time.astype(str)
    cleaned_df["hour"] = cleaned_df["datetime"].dt.hour
    cleaned_df["weekday"] = cleaned_df["datetime"].dt.weekday
    cleaned_df["day_name"] = cleaned_df["datetime"].dt.day_name()
    cleaned_df["week"] = cleaned_df["datetime"].dt.isocalendar().week.astype(int)
    cleaned_df["month"] = cleaned_df["datetime"].dt.month
    cleaned_df["year"] = cleaned_df["datetime"].dt.year
    cleaned_df["is_weekend"] = cleaned_df["weekday"] >= 5
    cleaned_df["period_of_day"] = cleaned_df["hour"].apply(classify_period_of_day)

    output_columns = [
        "datetime",
        "date",
        "time",
        "hour",
        "weekday",
        "day_name",
        "week",
        "month",
        "year",
        "is_weekend",
        "period_of_day",
        "transaction_id",
        "item",
    ]
    cleaned_df = cleaned_df[output_columns].sort_values(["datetime", "transaction_id", "item"]).reset_index(drop=True)
    cleaned_df.to_csv(CLEANED_FILE, index=False)

    quality_summary = pd.DataFrame(
        [
            {
                "raw_rows": len(raw_df),
                "cleaned_rows": len(cleaned_df),
                "rows_removed": len(raw_df) - len(cleaned_df),
                "unique_transactions": cleaned_df["transaction_id"].nunique(),
                "unique_items": cleaned_df["item"].nunique(),
                "start_date": cleaned_df["date"].min(),
                "end_date": cleaned_df["date"].max(),
                "missing_values_removed": missing_values_removed,
                "duplicate_rows_detected": int(raw_df.duplicated().sum()),
                "invalid_item_rows_removed": invalid_item_rows_removed,
                "invalid_datetime_rows_removed": invalid_datetime_rows_removed,
                "generated_sample_data": generated_sample_data,
            }
        ]
    )
    quality_summary.to_csv(OUTPUT_DIR / "data_quality_summary.csv", index=False)

    print(f"\nCleaned data saved: {CLEANED_FILE} ({len(cleaned_df):,} item records)")
    print(f"Data quality summary saved: {OUTPUT_DIR / 'data_quality_summary.csv'}")


if __name__ == "__main__":
    main()
