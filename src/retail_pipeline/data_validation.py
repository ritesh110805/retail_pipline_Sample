from __future__ import annotations

import pandas as pd


def validate_required_columns(df: pd.DataFrame, required_columns: list[str], context: str) -> None:
    missing_columns = [col for col in required_columns if col not in df.columns]
    if missing_columns:
        raise ValueError(f"{context} is missing required columns: {missing_columns}")


def validate_input_data(sales_df: pd.DataFrame, products_df: pd.DataFrame, stores_df: pd.DataFrame) -> None:
    validate_required_columns(sales_df, ["sale_id", "store_id", "product_id", "quantity", "sale_date", "amount"], "Sales data")
    validate_required_columns(products_df, ["product_id", "product_name", "price"], "Products data")
    validate_required_columns(stores_df, ["store_id", "store_name", "city"], "Stores data")

    if sales_df.empty:
        raise ValueError("Sales data is empty after loading")
    if products_df.empty:
        raise ValueError("Products data is empty after loading")
    if stores_df.empty:
        raise ValueError("Stores data is empty after loading")


def validate_cleaned_data(cleaned_sales_df: pd.DataFrame) -> None:
    if cleaned_sales_df.empty:
        raise ValueError("No valid sales records remain after cleaning")
    if cleaned_sales_df[["quantity", "amount", "sale_date"]].isnull().any().any():
        raise ValueError("Cleaned sales data still contains null values in critical fields")
