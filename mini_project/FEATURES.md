# Features

| Feature | How it's built | Why a model might use it | Leak check |
| --- | --- | --- | --- |
| ride_month | month number from ride_date | captures seasonal patterns | no target-derived information |
| ride_hour | numeric hour from rides | night and rush-hour behavior may differ | known before tip outcome |
| is_weekend | ride_date day-of-week >= 5 | weekend demand may differ | known before tip outcome |
| fare_per_km | fare_pkr divided by distance_km | distinguishes efficient and expensive rides | derived from pre-tip ride information |
| age_band | customer age cut into bands | represents nonlinear customer age patterns | known before tip outcome |
| tip_rate | tip_pkr divided by fare_pkr | normalized tip outcome for EDA | target-derived; excluded from prediction features |
