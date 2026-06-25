# Retail Data Engineering Pipeline

This project implements a complete retail data pipeline for the provided assignment using the CSV files in this workspace.

## What is included

- CSV loading
- Data cleaning and validation
- Dataset merging
- SQLite storage
- SQL query support
- Logging and error handling
- Basic visualization
- Modular Python functions

## Project structure

- main.py: entry point for running the pipeline
- src/retail_pipeline/: reusable ETL modules
- outputs/: generated CSVs, plots, and logs
- tests/: basic regression tests

## How to run

```bash
python main.py
```

## Outputs

- cleaned_sales.csv
- merged_sales.csv
- retail_sales.db
- revenue_by_city.png
- logs/retail_pipeline.log
