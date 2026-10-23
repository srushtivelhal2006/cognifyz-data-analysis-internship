"""
Unit Tests for Level 2 Analysis
Validates calculations and outputs for Tasks 1-4.
"""

import unittest
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.data_cleaner import clean_dataset
from tasks.level_2 import (
    run_task_1_restaurant_ratings,
    run_task_2_cuisine_combinations,
    run_task_3_geographic_analysis,
    run_task_4_restaurant_chains,
)


class TestLevel2(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.df = clean_dataset()

    def test_most_common_rating_range(self):
        """Verify Task 1: Most common rating range among rated restaurants."""
        res = run_task_1_restaurant_ratings(self.df)
        rated_ranges = res[res["Rating_Range"] != "0.0-1.9"]
        top_rated_range = rated_ranges.sort_values(by="Restaurant_Count", ascending=False).iloc[0]
        self.assertEqual(top_rated_range["Rating_Range"], "3.0-3.4")
        self.assertEqual(top_rated_range["Restaurant_Count"], 2490)

    def test_top_cuisine_combination(self):
        """Verify Task 2: Most common multi-cuisine combination."""
        res = run_task_2_cuisine_combinations(self.df)
        top_combo = res.sort_values(by="Combination_Count", ascending=False).iloc[0]
        self.assertIn("Chinese", top_combo["Sorted_Combination"])
        self.assertIn("North Indian", top_combo["Sorted_Combination"])
        self.assertEqual(top_combo["Combination_Count"], 616)

    def test_geographic_valid_coordinates(self):
        """Verify Task 3: Filtering of invalid (0.0, 0.0) coordinates."""
        res = run_task_3_geographic_analysis(self.df)
        self.assertGreater(len(res), 50)
        # Delhi NCR cities should dominate count
        self.assertEqual(res.iloc[0]["City"], "New Delhi")

    def test_restaurant_chains_count(self):
        """Verify Task 4: Detection of restaurant chains with >= 2 outlets."""
        res = run_task_4_restaurant_chains(self.df)
        self.assertEqual(len(res), 734)
        top_chain = res.sort_values(by="Outlet_Count", ascending=False).iloc[0]
        self.assertEqual(top_chain["Restaurant Name"], "Cafe Coffee Day")
        self.assertEqual(top_chain["Outlet_Count"], 83)


if __name__ == "__main__":
    unittest.main()
