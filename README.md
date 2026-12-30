# Student Performance ETL

A small practice ETL pipeline using Python, Pandas and SQLite.

1. Extract: read `students.csv` (randomly generated sample data, not real students)
2. Transform: remove duplicate IDs and missing marks, add Pass/Fail
3. Load: save to `students.db` and summarise by branch with SQL

## Run
    pip install pandas
    python etl.py
