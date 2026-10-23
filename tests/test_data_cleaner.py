"""
Unit Tests for Data Cleaner Module
Validates missing value imputation, type casting, and feature engineering.
"""

import unittest
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.data_cleaner import clean_dataset
from src.data_loader import load_raw_dataset


class TestDataCleaner(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.df_raw = load_raw_dataset()
        cls.df_clean = clean_dataset(cls.df_raw)

    def test_missing_cuisines_imputed(self):
        """Verify that all missing values in Cuisines are resolved with string 'Unknown'."""
        self.assertEqual(self.df_clean["Cuisines"].isnull().sum(), 0)
        self.assertIn("Unknown", self.df_clean["Cuisines"].values)
        unknown_count = (self.df_clean["Cuisines"] == "Unknown").sum()
        self.assertEqual(unknown_count, 9, "Exactly 9 records had missing cuisines in raw data.")

    def test_engineered_features_exist(self):
        """Verify presence and validity of engineered columns."""
        for feat in ["Cuisine_List", "Cuisine_Count", "Is_Rated", "Rating_Range", "Review_Length", "Review_Word_Count"]:
            self.assertIn(feat, self.df_clean.columns, f"Engineered column '{feat}' must be in cleaned DataFrame.")

    def test_rating_range_bounds(self):
        """Verify that Aggregate rating is bounded between 0.0 and 5.0."""
        self.assertGreaterEqual(self.df_clean["Aggregate rating"].min(), 0.0)
        self.assertLessEqual(self.df_clean["Aggregate rating"].max(), 5.0)

    def test_price_range_domain(self):
        """Verify that Price range values are strictly within [1, 2, 3, 4]."""
        unique_prices = set(self.df_clean["Price range"].unique())
        self.assertTrue(unique_prices.issubset({1, 2, 3, 4}))


if __name__ == "__main__":
    unittest.main()
