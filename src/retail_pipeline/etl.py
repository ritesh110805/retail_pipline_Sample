from __future__ import annotations

import logging
import numpy as np
import pandas as pd

from .data_validation import validate_cleaned_data, validate_input_data


def load_raw_data(sales_path, products_path, stores_path) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    sales_df = pd.read_csv(sales_path)
    products_df = pd.read_csv(products_path)
    stores_df = pd.read_csv(stores_path)
    return sales_df, products_df, stores_df


def clean_sales_data(sales_df: pd.DataFrame, logger: logging.Logger) -> pd.DataFrame:
    cleaned_df = sales_df.copy()
    initial_rows = len(cleaned_df)

    cleaned_df = cleaned_df.drop_duplicates()
    logger.info("Dropped %s duplicate rows", initial_rows - len(cleaned_df))

    cleaned_df["quantity"] = pd.to_numeric(cleaned_df["quantity"], errors="coerce")
    cleaned_df["quantity"] = cleaned_df["quantity"].fillna(0)
    cleaned_df["amount"] = pd.to_numeric(cleaned_df["amount"], errors="coerce")
    cleaned_df["sale_date"] = pd.to_datetime(cleaned_df["sale_date"], errors="coerce")

    cleaned_df = cleaned_df.dropna(subset=["quantity", "amount", "sale_date"])
    cleaned_df = cleaned_df.reset_index(drop=True)

    validate_cleaned_data(cleaned_df)
    logger.info("Cleaned sales data retained %s rows", len(cleaned_df))
    return cleaned_df


def merge_datasets(sales_df: pd.DataFrame, products_df: pd.DataFrame, stores_df: pd.DataFrame, logger: logging.Logger) -> pd.DataFrame:
    validate_input_data(sales_df, products_df, stores_df)

    merged_df = sales_df.merge(products_df, on="product_id", how="left")
    merged_df = merged_df.merge(stores_df, on="store_id", how="left")

    missing_price = merged_df["price"].isna().sum()
    if missing_price:
        logger.warning("%s sales rows have missing product price information", missing_price)

    missing_store_data = merged_df[["store_name", "city"]].isnull().any(axis=1).sum()
    if missing_store_data:
        logger.warning("%s sales rows have missing store dimension information", missing_store_data)

    merged_df["total_revenue"] = merged_df["quantity"] * merged_df["price"]
    merged_df["total_revenue"] = merged_df["total_revenue"].fillna(0)
    return merged_df
