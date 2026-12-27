"""Assignment B3: clean a messy student survey (data/survey_dirty.csv).

Write each function, then `clean_survey` that chains them, and `validate_survey` that checks the
result. Record every decision in DECISIONS.md (graded by hand).

    uv run pytest -v
"""

import pandas as pd

CITY_ALIASES = {  # keep
    "lhr": "Lahore", "lahore": "Lahore", "khi": "Karachi", "karachi": "Karachi",
    "isb": "Islamabad", "islamabad": "Islamabad", "pindi": "Rawalpindi", "rawalpindi": "Rawalpindi",
    "faisalabad": "Faisalabad", "multan": "Multan", "peshawar": "Peshawar", "quetta": "Quetta",
}
TIMESTAMP_FORMATS = ["%Y-%m-%d %H:%M", "%d/%m/%Y %I:%M %p"]  # keep
MIN_AGE, MAX_AGE = 16, 60  # keep
COLUMNS = ["respondent_id", "timestamp", "email", "age", "city", "monthly_spend", "satisfaction",
           "would_recommend"]  # keep


def parse_timestamp(raw: pd.Series) -> pd.Series:
    """Parse both TIMESTAMP_FORMATS (the second is day-first with AM/PM). Anything else -> NaT."""
    first = pd.to_datetime(raw, format=TIMESTAMP_FORMATS[0], errors="coerce")
    second = pd.to_datetime(raw, format=TIMESTAMP_FORMATS[1], errors="coerce")
    return first.fillna(second)


def clean_email(raw: pd.Series) -> pd.Series:
    """Strip spaces and lower-case."""
    return raw.astype("string").str.strip().str.lower()


def clean_age(raw: pd.Series) -> pd.Series:
    """Take the number at the START of the text ("19 years" -> 19, "21.0" -> 21; "twenty" -> missing),
    then set ages outside MIN_AGE..MAX_AGE to missing. Return dtype "Int64".

    Hint: raw.astype("string").str.extract(r"^\\s*(\\d+(?:\\.\\d+)?)")[0], then pd.to_numeric.
    """
    numbers = raw.astype("string").str.extract(r"^\s*(\d+(?:\.\d+)?)")[0]
    ages = pd.to_numeric(numbers, errors="coerce").round().astype("Int64")
    return ages.mask(~ages.between(MIN_AGE, MAX_AGE))


def clean_city(raw: pd.Series) -> pd.Series:
    """Strip, lower-case and map through CITY_ALIASES; unknown -> missing."""
    normalized = raw.astype("string").str.strip().str.lower()
    return normalized.map(CITY_ALIASES).astype("string")


def parse_spend(raw: pd.Series) -> pd.Series:
    """Monthly spend in rupees as a float: "Rs 5,000" -> 5000, "28750" -> 28750, "3.5k" -> 3500.

    Remove "Rs", spaces and commas; a trailing "k" means thousands. Anything else -> missing.
    """
    text = raw.astype("string").str.strip().str.replace(r"(?i)^rs\s*", "", regex=True)
    text = text.str.replace(",", "", regex=False)
    thousands = text.str.fullmatch(r"(?i)\d+(?:\.\d+)?k")
    values = pd.to_numeric(text.str.replace(r"(?i)k$", "", regex=True), errors="coerce")
    values = values.where(~thousands, values * 1000)
    return values.astype("float64")


def clean_satisfaction(raw: pd.Series) -> pd.Series:
    """A whole number from 1 to 5: accept "4", "4 stars", "1 star". Anything else ("3.5", "7", "good",
    "") -> missing. Return dtype "Int64".

    Hint: raw.astype("string").str.extract(r"^\\s*([1-5])(?:\\s*stars?)?\\s*$")[0]
    """
    numbers = raw.astype("string").str.extract(r"^\s*([1-5])(?:\s*stars?)?\s*$")[0]
    return pd.to_numeric(numbers, errors="coerce").astype("Int64")


def clean_recommend(raw: pd.Series) -> pd.Series:
    """"Yes"/"yes"/"Y" -> "Yes", "No"/"no"/"N" -> "No", anything else -> missing."""
    normalized = raw.astype("string").str.strip().str.lower()
    return normalized.map({"yes": "Yes", "y": "Yes", "no": "No", "n": "No"}).astype("string")


def deduplicate(df: pd.DataFrame) -> pd.DataFrame:
    """Drop exact duplicate rows, then keep only the LATEST response (by timestamp) for each email.

    Run this on data whose timestamp and email columns are already cleaned.
    """
    out = df.drop_duplicates()
    return out.sort_values("timestamp", na_position="first").drop_duplicates("email", keep="last")


def clean_survey(raw: pd.DataFrame) -> pd.DataFrame:
    """Apply every cleaner to its column, then deduplicate. Return the COLUMNS in order, sorted by
    respondent_id, with a fresh 0..n-1 index."""
    df = raw.copy()
    df["timestamp"] = parse_timestamp(df["timestamp"])
    df["email"] = clean_email(df["email"])
    df["age"] = clean_age(df["age"])
    df["city"] = clean_city(df["city"])
    df["monthly_spend"] = parse_spend(df["monthly_spend"])
    df["satisfaction"] = clean_satisfaction(df["satisfaction"])
    df["would_recommend"] = clean_recommend(df["would_recommend"])
    df = deduplicate(df)
    df = df[COLUMNS].sort_values("respondent_id").reset_index(drop=True)
    return df


def validate_survey(df: pd.DataFrame) -> list[str]:
    """Return a list of problems ([] if clean). Check, in this order:

    - "missing columns" if any of COLUMNS is absent (and return straight away)
    - "duplicate emails" if any email appears more than once
    - "bad timestamps" if any timestamp is missing
    - "age out of range" if any non-missing age is outside MIN_AGE..MAX_AGE
    - "bad satisfaction" if any non-missing satisfaction is outside 1..5
    - "unknown city" if any non-missing city is not one of CITY_ALIASES' values
    """
    problems = []
    if any(column not in df.columns for column in COLUMNS):
        return ["missing columns"]
    emails = clean_email(df["email"])
    if emails.dropna().duplicated().any():
        problems.append("duplicate emails")
    timestamps = parse_timestamp(df["timestamp"]) if not pd.api.types.is_datetime64_any_dtype(df["timestamp"]) else df["timestamp"]
    if timestamps.isna().any():
        problems.append("bad timestamps")
    age_text = df["age"].astype("string")
    extracted_ages = pd.to_numeric(age_text.str.extract(r"^\s*(\d+(?:\.\d+)?)")[0], errors="coerce")
    if extracted_ages.dropna().lt(MIN_AGE).any() or extracted_ages.dropna().gt(MAX_AGE).any():
        problems.append("age out of range")
    satisfaction_raw = df["satisfaction"].astype("string")
    satisfaction_clean = clean_satisfaction(df["satisfaction"])
    satisfaction_is_invalid = satisfaction_raw.str.strip().notna() & satisfaction_raw.str.strip().ne("") & satisfaction_clean.isna()
    if satisfaction_is_invalid.any():
        problems.append("bad satisfaction")
    city_values = set(CITY_ALIASES.values())
    cities = clean_city(df["city"])
    city_raw = df["city"].astype("string")
    normalized_raw_city = city_raw.str.strip().str.lower()
    unknown_city = (
        city_raw.str.strip().notna()
        & city_raw.str.strip().ne("")
        & (cities.isna() | ~normalized_raw_city.isin({value.lower() for value in city_values}))
    )
    if unknown_city.any():
        problems.append("unknown city")
    return problems
