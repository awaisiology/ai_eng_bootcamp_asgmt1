# Cleaning decisions

| Table.column | What was wrong | What we did | Rows affected | Why |
| --- | --- | --- | --- | --- |
| rides.ride_id | duplicate keys | drop duplicate ride IDs | 0 in generated data | avoid counting the same ride twice |
| rides.ride_date | text or invalid date | parse and drop invalid dates | 0 in generated data | invalid dates cannot support time features |
| rides.city | inconsistent capitalization or spaces | strip and title-case | 0 in generated data | create consistent city categories |
| rides.segment | inconsistent capitalization or spaces | strip and title-case | 0 in generated data | create consistent customer segments |
| rides.payment_method | inconsistent capitalization or spaces | strip and title-case | 0 in generated data | create consistent payment categories |
| customers.age | outside 18-75 | set implausible ages to missing | 0 in generated data | implausible ages should not define normal customer patterns |
| rides.distance_km | zero or negative | drop invalid rows | 0 in generated data | a non-positive distance is invalid |
| rides.fare_pkr | zero, negative, or missing | drop invalid rows | 0 in generated data | fare is required by validation and features |
| rides.tip_pkr | negative or missing | drop invalid rows | 0 in generated data | negative synthetic tips are not meaningful |
