# Mini-project: What predicts taxi tips?

**Team:** Module 2 synthetic data mini-project

## Question

Which ride and customer characteristics are associated with larger tips in synthetic Pakistani ride-hailing data?

## Data sources

- `data/raw/customers.csv`: 3,000 synthetic customers with age, city, segment, and signup date.
- `data/raw/rides.csv`: 15,000 synthetic rides with date, hour, distance, fare, tip, payment, and passengers.
- Licence: synthetic demonstration data created for this assignment; no third-party licence restrictions.
- The tables join on `customer_id`.

## Run

```bash
uv sync
uv run python generate_dummy_data.py
uv run python run_pipeline.py config.json
uv run pytest -v
uv run jupyter notebook notebooks/eda.ipynb
```

The pipeline writes `output/clean.parquet` and `output/features.parquet`.

## Key findings

The EDA is based on synthetic data and must not be interpreted as real-world rider behavior. The report compares tip rate by city, customer segment, payment method, ride hour, and distance.

## Project files

- `generate_dummy_data.py`: deterministic dummy-data generator
- `src/project/extract.py`: reads and joins both source tables
- `src/project/validate.py`: stops on invalid required data
- `src/project/clean.py`: removes duplicates and invalid ranges
- `src/project/features.py`: adds model-ready features
- `src/project/load.py`: writes Parquet outputs
- `DECISIONS.md`: cleaning choices and affected-row counts
- `FEATURES.md`: feature definitions and leakage checks
