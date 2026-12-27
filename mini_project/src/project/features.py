"""Features: build the model-ready table. Split before fitting anything (see Topic 6)."""

import pandas as pd
import numpy as np


def build_feature_table(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    out["ride_month"] = out["ride_date"].dt.month
    out["ride_hour"] = pd.to_numeric(out["ride_hour"], errors="coerce")
    out["is_weekend"] = out["ride_date"].dt.day_of_week.ge(5)
    out["fare_per_km"] = (out["fare_pkr"] / out["distance_km"]).round(2)
    out["age_band"] = pd.cut(
        out["age"],
        bins=[17, 25, 35, 50, 75, np.inf],
        right=True,
        labels=["18-25", "26-35", "36-50", "51-75", "75+"],
    ).astype("string")
    out["tip_rate"] = (out["tip_pkr"] / out["fare_pkr"] * 100).round(2)
    return out
