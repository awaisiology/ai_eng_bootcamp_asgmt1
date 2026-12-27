"""Extract: read the raw files listed in the config."""

import pandas as pd
from pathlib import Path


def read_all(config: dict) -> pd.DataFrame:
    """Read your raw files from config["raw_dir"], join them, and return one DataFrame."""
    raw_dir = Path(config["raw_dir"])
    customers = pd.read_csv(
        raw_dir / "customers.csv",
        parse_dates=["signup_date"],
    )
    rides = pd.read_csv(
        raw_dir / "rides.csv",
        parse_dates=["ride_date"],
    )
    return rides.merge(customers, on="customer_id", how="left", validate="many_to_one")
