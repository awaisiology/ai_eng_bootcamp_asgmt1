"""Validate: return a list of problems; an empty list means the data can go on."""

import pandas as pd


def check(df: pd.DataFrame) -> list[str]:
    """Check required columns, duplicates on your key, value ranges and missing values."""
    required = [
        "ride_id",
        "customer_id",
        "ride_date",
        "city",
        "distance_km",
        "fare_pkr",
        "tip_pkr",
        "payment_method",
        "age",
        "segment",
    ]
    problems = []
    missing = [column for column in required if column not in df.columns]
    if missing:
        return [f"missing columns: {', '.join(missing)}"]
    if df["ride_id"].duplicated().any():
        problems.append("duplicate ride_id")
    if df["fare_pkr"].isna().any() or (df["fare_pkr"] <= 0).any():
        problems.append("invalid fare_pkr")
    if df["tip_pkr"].isna().any() or (df["tip_pkr"] < 0).any():
        problems.append("invalid tip_pkr")
    if df["distance_km"].isna().any() or (df["distance_km"] <= 0).any():
        problems.append("invalid distance_km")
    if df["customer_id"].isna().any():
        problems.append("missing customer_id")
    return problems
