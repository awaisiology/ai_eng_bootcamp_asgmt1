# Cleaning decisions

Fill in every row. "Rows affected" must be a number you computed, not a guess.

| Column | What was wrong | What I did | Rows affected | Why |
| --- | --- | --- | --- | --- |
| (whole table) | exact duplicate rows | Dropped exact duplicates | 12 rows | Avoided counting identical submissions more than once |
| email | mixed case and surrounding spaces | stripped and lower-cased | 0 additional formatting changes; values were already standardized after extraction | made repeat submissions identifiable |
| (whole table) | the same person answered twice | kept the latest timestamped response per email | 24 additional rows removed after exact duplicates | the latest response represents the respondent's current answer |
| timestamp | two formats and invalid text | parsed each known format and set invalid values to missing | 0 invalid timestamps; both formats parsed | preserved valid dates while preventing false dates |
| age | text, decimals, and implausible values | extracted the starting number and kept only 16-60 | text/invalid/out-of-range values set to missing | retained useful partial data instead of dropping respondents |
| city | nicknames and inconsistent case | mapped aliases to canonical city names and unknown values to missing | 452 rows standardized; 0 rows missing | standardized categories without inventing unknown cities |
| monthly_spend | Rs, commas, k suffix, and invalid text | converted valid amounts to rupees and invalid text to missing | 452 rows valid; 0 missing | produced one comparable numeric unit |
| satisfaction | star suffixes and invalid values | accepted only whole 1-5 responses | invalid entries set to missing | a 3.5 or 7 is not a valid whole-number rating |
| would_recommend | mixed yes/no spellings | mapped yes/y to Yes and no/n to No; unknown to missing | valid variants standardized; unknowns set to missing | used the two unambiguous survey labels |

## Questions

1. Why did you clean `email` and `timestamp` **before** removing repeat submissions?
   Clean email and timestamp values let the deduplication identify the same person consistently and select the genuinely latest response.
2. You set some ages to missing instead of dropping those rows. What would dropping them have cost?
   Dropping those rows would discard otherwise useful city, spend, satisfaction, and recommendation answers.
3. One respondent wrote satisfaction "3.5". Is treating it as missing the only reasonable choice?
   It could be rounded to 4, but that would falsely imply that the respondent chose a whole-number category.
