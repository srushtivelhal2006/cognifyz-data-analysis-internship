"""
Data Cleaning and Feature Engineering Module
Performs data validation, missing value imputation, and feature creation.
"""

from pathlib import Path
from typing import Optional, Union, Tuple
import pandas as pd
import numpy as np

from src.data_loader import load_raw_dataset, get_project_root


def clean_dataset(df_raw: Optional[pd.DataFrame] = None) -> pd.DataFrame:
    """
    Cleans and enhances the raw restaurant dataset.
    Returns a new DataFrame; does not modify the input DataFrame.
    """
    if df_raw is None:
        df = load_raw_dataset()
    else:
        df = df_raw.copy()

    # 1. Trim leading and trailing whitespace from string columns
    str_cols = df.select_dtypes(include=["object"]).columns
    for col in str_cols:
        df[col] = df[col].astype(str).str.strip()

    # 2. Impute missing Cuisines (9 records were null)
    df["Cuisines"] = df["Cuisines"].fillna("Unknown").astype(str).str.strip()
    df["Cuisines"] = df["Cuisines"].replace(["nan", "None", ""], "Unknown")

    # 3. Numeric type casting and validation
    df["Restaurant ID"] = df["Restaurant ID"].astype(np.int64)
    df["Country Code"] = df["Country Code"].astype(np.int64)
    df["Longitude"] = pd.to_numeric(df["Longitude"], errors="coerce").fillna(0.0)
    df["Latitude"] = pd.to_numeric(df["Latitude"], errors="coerce").fillna(0.0)
    df["Average Cost for two"] = pd.to_numeric(df["Average Cost for two"], errors="coerce").fillna(0).astype(np.int64)
    df["Price range"] = pd.to_numeric(df["Price range"], errors="coerce").fillna(1).astype(int)
    df["Aggregate rating"] = pd.to_numeric(df["Aggregate rating"], errors="coerce").fillna(0.0).astype(float)
    df["Votes"] = pd.to_numeric(df["Votes"], errors="coerce").fillna(0).astype(np.int64)

    # 4. Feature Engineering
    # Cuisine tokenization
    df["Cuisine_List"] = df["Cuisines"].apply(
        lambda x: [c.strip() for c in str(x).split(",") if c.strip() and c.strip() != "Unknown"]
    )
    df["Cuisine_Count"] = df["Cuisine_List"].apply(len)

    # Rated vs Unrated Indicator
    df["Is_Rated"] = df["Aggregate rating"] > 0.0

    # Rating discrete bins
    bins = [-0.1, 1.9, 2.4, 2.9, 3.4, 3.9, 4.4, 5.0]
    labels = ["0.0-1.9", "2.0-2.4", "2.5-2.9", "3.0-3.4", "3.5-3.9", "4.0-4.4", "4.5-5.0"]
    df["Rating_Range"] = pd.cut(df["Aggregate rating"], bins=bins, labels=labels)

    # Text length metrics for Rating text
    df["Review_Length"] = df["Rating text"].apply(len)
    df["Review_Word_Count"] = df["Rating text"].apply(lambda x: len(x.split()))

    return df


def get_cleaned_data(save_to_disk: bool = True) -> pd.DataFrame:
    """
    Returns the cleaned dataset, optionally caching/saving to data/processed/cleaned_dataset.csv.
    """
    root = get_project_root()
    processed_file = root / "data" / "processed" / "cleaned_dataset.csv"

    if processed_file.exists():
        df = pd.read_csv(processed_file)
        # Rehydrate list column
        if "Cuisine_List" in df.columns and isinstance(df["Cuisine_List"].iloc[0], str):
            import ast
            df["Cuisine_List"] = df["Cuisine_List"].apply(lambda x: ast.literal_eval(x) if isinstance(x, str) and x.startswith("[") else [])
        return df

    df_cleaned = clean_dataset()
    if save_to_disk:
        processed_file.parent.mkdir(parents=True, exist_ok=True)
        # Save without list repr issues or as standard csv
        df_cleaned.to_csv(processed_file, index=False)

    return df_cleaned


if __name__ == "__main__":
    df = clean_dataset()
    root = get_project_root()
    dest = root / "data" / "processed" / "cleaned_dataset.csv"
    dest.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(dest, index=False)
    print(f"Data Cleaner: Processed {len(df)} records. Saved to {dest}")
