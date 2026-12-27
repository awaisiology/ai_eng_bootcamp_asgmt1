"""Generate the synthetic customer and ride tables used by the mini-project."""

from pathlib import Path

import numpy as np
import pandas as pd


SEED = 42
OUT_DIR = Path("data/raw")


def main() -> None:
    rng = np.random.default_rng(SEED)
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    customer_count = 3000
    cities = ["Lahore", "Karachi", "Islamabad", "Peshawar"]
    segments = ["Student", "Professional", "Business"]
    customers = pd.DataFrame(
        {
            "customer_id": np.arange(1001, 1001 + customer_count),
            "age": rng.integers(18, 76, customer_count),
            "city": rng.choice(cities, customer_count, p=[0.32, 0.28, 0.22, 0.18]),
            "segment": rng.choice(segments, customer_count, p=[0.30, 0.45, 0.25]),
            "signup_date": pd.to_datetime("2024-01-01")
            + pd.to_timedelta(rng.integers(0, 730, customer_count), unit="D"),
        }
    )

    ride_count = 15000
    customer_ids = rng.choice(customers["customer_id"], ride_count)
    customer_lookup = customers.set_index("customer_id")
    ride_dates = pd.to_datetime("2025-01-01") + pd.to_timedelta(
        rng.integers(0, 365, ride_count), unit="D"
    )
    ride_hours = rng.integers(5, 24, ride_count)
    distances = np.round(rng.gamma(shape=2.2, scale=3.2, size=ride_count) + 1.0, 2)
    distances = np.clip(distances, 1.0, 30.0)
    payment_methods = rng.choice(
        ["Card", "Cash", "Mobile Wallet"],
        ride_count,
        p=[0.42, 0.38, 0.20],
    )
    selected_customers = customer_lookup.loc[customer_ids]
    fare = (
        250
        + distances * 95
        + np.where(payment_methods == "Card", 25, 0)
        + np.where((ride_hours >= 22) | (ride_hours <= 6), 180, 0)
        + rng.normal(0, 180, ride_count)
    )
    fare = np.round(np.clip(fare, 350, 3500), 0)

    segment_values = selected_customers["segment"].to_numpy()
    base_tip = np.where(segment_values == "Business", 0.13, np.where(segment_values == "Professional", 0.09, 0.06))
    payment_effect = np.where(payment_methods == "Card", 0.035, np.where(payment_methods == "Mobile Wallet", 0.020, 0))
    night_effect = np.where((ride_hours >= 22) | (ride_hours <= 6), 0.015, 0)
    tip_probability = np.clip(base_tip + payment_effect + night_effect + rng.normal(0, 0.018, ride_count), 0.01, 0.22)
    tips = np.round(fare * tip_probability, 0)

    rides = pd.DataFrame(
        {
            "ride_id": np.arange(50001, 50001 + ride_count),
            "customer_id": customer_ids,
            "ride_date": ride_dates,
            "ride_hour": ride_hours,
            "distance_km": distances,
            "fare_pkr": fare,
            "tip_pkr": tips,
            "payment_method": payment_methods,
            "passengers": rng.integers(1, 5, ride_count),
        }
    )

    customers.to_csv(OUT_DIR / "customers.csv", index=False)
    rides.to_csv(OUT_DIR / "rides.csv", index=False)
    print(f"Created {len(customers)} customers and {len(rides)} rides")


if __name__ == "__main__":
    main()
