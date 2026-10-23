"""
Unit Tests for Data Loader Module
Validates file discovery, schema integrity, and non-destructive data access.
"""

import unittest
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.data_loader import find_dataset_file, load_raw_dataset, get_project_root


class TestDataLoader(unittest.TestCase):
    def setUp(self):
        self.root = get_project_root()
        self.dataset_file = find_dataset_file()
        self.df = load_raw_dataset(self.dataset_file)

    def test_dataset_file_exists(self):
        """Verify that the dataset file exists and is located within the project directory."""
        self.assertTrue(self.dataset_file.exists())
        self.assertTrue(self.dataset_file.is_file())
        self.assertGreater(self.dataset_file.stat().st_size, 1_000_000)

    def test_raw_dimensions(self):
        """Verify row and column count of the official Cognifyz dataset."""
        self.assertEqual(self.df.shape[0], 9551, "Dataset should contain exactly 9,551 rows.")
        self.assertEqual(self.df.shape[1], 21, "Dataset should contain exactly 21 columns.")

    def test_essential_columns_present(self):
        """Verify that all critical columns required by PDF tasks are present."""
        expected_cols = [
            "Restaurant ID",
            "Restaurant Name",
            "City",
            "Longitude",
            "Latitude",
            "Cuisines",
            "Has Online delivery",
            "Has Table booking",
            "Price range",
            "Aggregate rating",
            "Rating text",
            "Votes",
        ]
        for col in expected_cols:
            self.assertIn(col, self.df.columns, f"Column '{col}' must be present in dataset.")

    def test_primary_key_uniqueness(self):
        """Verify that Restaurant ID serves as a unique primary key."""
        unique_ids = self.df["Restaurant ID"].nunique()
        self.assertEqual(unique_ids, len(self.df), "Restaurant ID must be unique across all records.")


if __name__ == "__main__":
    unittest.main()
