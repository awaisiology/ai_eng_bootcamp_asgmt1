"""Clean: one small function per problem, chained in clean_all. Log each decision in DECISIONS.md."""

import pandas as pd


def clean_all(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    out = out.drop_duplicates("ride_id")
    out["ride_date"] = pd.to_datetime(out["ride_date"], errors="coerce")
    out["city"] = out["city"].astype("string").str.strip().str.title()
    out["segment"] = out["segment"].astype("string").str.strip().str.title()
    out["payment_method"] = out["payment_method"].astype("string").str.strip().str.title()
    out["age"] = pd.to_numeric(out["age"], errors="coerce").where(
        lambda age: age.between(18, 75)
    )
    out = out.loc[
        out["ride_date"].notna()
        & out["distance_km"].gt(0)
        & out["fare_pkr"].gt(0)
        & out["tip_pkr"].ge(0)
    ].copy()
    out = out.reset_index(drop=True)
    return out
