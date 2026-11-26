# Masar capstone: submission

Name: Abdulaziz Faiz Alotaibi

Branch: capstone

Link: https://github.com/AbdulazizAlotaibii/masar-lakehouse/tree/capstone

## What I built

1. Bronze: Raw data ingestion into Delta tables with lineage metadata.
2. Silver (dbt): Data cleaning, transformation and validation.
3. Delta control: Positive fare constraint and schema evolution.
4. Gold: Trip features using previous-hour demand.
5. Consumer: ML training dataset without raw PII columns.
6. Pipeline: Successfully executed make pipeline from a clean state.
7. Proof: Verified layer counts and Delta time travel.

## Counts per layer

| Layer | Table | Rows |
|---|---|---:|
| Bronze | trips | 48,200 |
| Bronze | drivers | 1,850 |
| Bronze | gps_pings | 120,000 |
| Silver | trips | 44,371 |
| Gold | trip_features | 44,371 |
| Gold | training_set | 44,371 |

## Time travel

- Version 1: 44,371 rows.
- Version 2: 44,370 rows after temporary deletion.
- Version 3: 44,371 rows after restoration.
- Time travel: PASSED.

## Validation

- dbt tests: 5/5 passed.
- Great Expectations: 7/7 passed.
- Invalid fare insertion: rejected.
- Schema evolution: passed.
- Raw PII exclusion: passed.
- Temporal leakage mismatches: 0.
- Pipeline: completed successfully.

## Steps the trainer handed over (if any)

None.

## One thing I would improve

Implement automated data quarantine and improve pipeline monitoring.