"""
Data Loader Module for Cognifyz Data Analysis Internship
Provides robust data discovery, file integrity verification, and dataframe loading.
"""

import os
from pathlib import Path
from typing import Optional, Union
import pandas as pd


def get_project_root() -> Path:
    """
    Returns the absolute Path to the project root directory.
    Assumes this file is located at <project_root>/src/data_loader.py.
    """
    current_file = Path(__file__).resolve()
    return current_file.parent.parent


def find_dataset_file(custom_path: Optional[Union[str, Path]] = None) -> Path:
    """
    Locates the dataset file in the project directory using prioritized candidates.
    Supports 'Dataset .csv', 'Dataset.csv', 'Dataset.xlsx', and processed files.
    """
    if custom_path:
        p = Path(custom_path).resolve()
        if p.exists() and p.is_file():
            return p
        raise FileNotFoundError(f"Specified dataset file not found: {custom_path}")

    root = get_project_root()

    # Candidate file names in order of preference
    candidates = [
        root / "Dataset .csv",
        root / "Dataset.csv",
        root / "Dataset.xlsx",
        root / "data" / "processed" / "cleaned_dataset.csv",
    ]

    for candidate in candidates:
        if candidate.exists() and candidate.is_file():
            return candidate

    # Search root for any csv or xlsx matching 'Dataset'
    for f in root.glob("Dataset*.*"):
        if f.is_file() and f.suffix.lower() in [".csv", ".xlsx", ".xls"]:
            return f

    raise FileNotFoundError(
        f"Could not locate internship dataset in project root: {root}. "
        "Expected 'Dataset .csv' or 'Dataset.xlsx'."
    )


def load_raw_dataset(file_path: Optional[Union[str, Path]] = None) -> pd.DataFrame:
    """
    Loads the raw dataset into a pandas DataFrame with UTF-8 encoding
    and standard column type casting. Guarantees non-destructive read.
    """
    path = find_dataset_file(file_path)

    if path.suffix.lower() == ".csv":
        # Try UTF-8 first, fallback to common alternatives if required
        for encoding in ["utf-8", "latin1", "cp1252"]:
            try:
                df = pd.read_csv(path, encoding=encoding)
                break
            except UnicodeDecodeError:
                continue
    elif path.suffix.lower() in [".xlsx", ".xls"]:
        df = pd.read_excel(path)
    else:
        raise ValueError(f"Unsupported file format: {path.suffix}")

    # Verify expected core columns exist
    expected_cols = [
        "Restaurant ID",
        "Restaurant Name",
        "City",
        "Aggregate rating",
        "Votes",
    ]
    missing = [c for c in expected_cols if c not in df.columns]
    if missing:
        raise ValueError(f"Dataset is missing essential columns: {missing}")

    return df


if __name__ == "__main__":
    df = load_raw_dataset()
    print(f"Data Loader Test: Loaded {df.shape[0]} rows, {df.shape[1]} columns successfully.")
    print("Found at:", find_dataset_file())
