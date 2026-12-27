"""Replace these with real tests of your cleaning, validation and feature functions."""

import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from project import load  # noqa: E402


def test_save_round_trip(tmp_path):
    path = load.save(pd.DataFrame({"a": [1, 2]}), tmp_path / "x.parquet")
    assert pd.read_parquet(path)["a"].tolist() == [1, 2]


def test_validation_catches_bad_rows():
    from project import validate

    data = pd.DataFrame(
        {
            "ride_id": [1, 1],
            "customer_id": [10, 11],
            "ride_date": pd.to_datetime(["2025-01-01", "2025-01-02"]),
            "city": ["Lahore", "Karachi"],
            "distance_km": [5.0, 0],
            "fare_pkr": [500, 0],
            "tip_pkr": [50, -1],
            "payment_method": ["Card", "Cash"],
            "age": [30, 40],
            "segment": ["Student", "Professional"],
        }
    )
    problems = validate.check(data)
    assert "duplicate ride_id" in problems
    assert "invalid fare_pkr" in problems
    assert "invalid tip_pkr" in problems
    assert "invalid distance_km" in problems


def test_cleaning_removes_bad_values_and_duplicates():
    from project import clean

    data = pd.DataFrame(
        {
            "ride_id": [1, 1, 2],
            "ride_date": ["2025-01-01", "2025-01-01", "bad"],
            "city": [" lahore ", " lahore ", "karachi"],
            "segment": [" student ", " student ", "business"],
            "payment_method": [" card ", " card ", "cash"],
            "age": [20, 20, 90],
            "distance_km": [5, 5, 10],
            "fare_pkr": [500, 500, 1000],
            "tip_pkr": [50, 50, 100],
        }
    )
    out = clean.clean_all(data)
    assert len(out) == 1
    assert out.iloc[0]["city"] == "Lahore"


def test_feature_table_adds_model_features():
    from project import features

    data = pd.DataFrame(
        {
            "ride_date": pd.to_datetime(["2025-01-04", "2025-01-05"]),
            "ride_hour": [10, 23],
            "age": [22, 40],
            "distance_km": [10.0, 20.0],
            "fare_pkr": [1000.0, 2000.0],
            "tip_pkr": [100.0, 200.0],
        }
    )
    out = features.build_feature_table(data)
    assert {"ride_month", "is_weekend", "fare_per_km", "age_band", "tip_rate"} <= set(out.columns)
    assert out["fare_per_km"].tolist() == [100.0, 100.0]


def test_extraction_has_joined_output(tmp_path):
    from project import extract

    data_dir = tmp_path
    pd.DataFrame(
        {"customer_id": [1], "age": [30], "city": ["Lahore"], "segment": ["Student"], "signup_date": ["2024-01-01"]}
    ).to_csv(data_dir / "customers.csv", index=False)
    pd.DataFrame(
        {"ride_id": [10], "customer_id": [1], "ride_date": ["2025-01-01"], "distance_km": [5], "fare_pkr": [500], "tip_pkr": [50]}
    ).to_csv(data_dir / "rides.csv", index=False)
    out = extract.read_all({"raw_dir": str(data_dir)})
    assert len(out) == 1
    assert {"customer_id", "city", "fare_pkr"} <= set(out.columns)


def test_dummy_pipeline_sources_have_10k_rows():
    root = Path(__file__).resolve().parents[1]
    customers = pd.read_csv(root / "data/raw/customers.csv")
    rides = pd.read_csv(root / "data/raw/rides.csv")
    assert len(customers) >= 1000
    assert len(rides) >= 10000
