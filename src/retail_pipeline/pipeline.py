from __future__ import annotations

import sqlite3
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

from .config import DB_PATH, OUTPUT_DIR, PRODUCTS_PATH, SALES_PATH, STORES_PATH
from .etl import clean_sales_data, load_raw_data, merge_datasets
from .logging_utils import setup_logger
from .data_validation import validate_cleaned_data, validate_input_data


def run_pipeline() -> dict[str, object]:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    logger = setup_logger(log_file=OUTPUT_DIR / "retail_pipeline.log")

    logger.info("Starting retail pipeline")
    sales_df, products_df, stores_df = load_raw_data(SALES_PATH, PRODUCTS_PATH, STORES_PATH)
    validate_input_data(sales_df, products_df, stores_df)

    cleaned_sales_df = clean_sales_data(sales_df, logger)
    cleaned_sales_df.to_csv(OUTPUT_DIR / "cleaned_sales.csv", index=False)

    merged_df = merge_datasets(cleaned_sales_df, products_df, stores_df, logger)
    merged_df.to_csv(OUTPUT_DIR / "merged_sales.csv", index=False)

    with sqlite3.connect(DB_PATH) as conn:
        merged_df.to_sql("retail_sales", conn, if_exists="replace", index=False)
        logger.info("Wrote merged dataset to SQLite database")

    summary = {
        "transactions": int(len(merged_df)),
        "total_revenue": float(merged_df["total_revenue"].sum()),
        "top_city": merged_df.groupby("city")["total_revenue"].sum().sort_values(ascending=False).index[0],
        "top_product": merged_df.groupby("product_name")["quantity"].sum().sort_values(ascending=False).index[0],
    }

    city_revenue = merged_df.groupby("city")["total_revenue"].sum().sort_values(ascending=False)
    city_revenue.plot(kind="bar", figsize=(8, 4))
    plt.title("Revenue by City")
    plt.xlabel("City")
    plt.ylabel("Revenue")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "revenue_by_city.png")
    plt.close()

    logger.info("Pipeline completed successfully")
    return summary
