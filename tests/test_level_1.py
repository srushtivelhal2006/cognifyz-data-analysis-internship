"""
Unit Tests for Level 1 Analysis
Validates calculations and outputs for Tasks 1-4.
"""

import unittest
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.data_cleaner import clean_dataset
from tasks.level_1 import (
    run_task_1_top_cuisines,
    run_task_2_city_analysis,
    run_task_3_price_range_distribution,
    run_task_4_online_delivery,
)


class TestLevel1(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.df = clean_dataset()

    def test_top_three_cuisines(self):
        """Verify Task 1: Top 3 cuisines and their rank ordering."""
        res = run_task_1_top_cuisines(self.df)
        self.assertGreaterEqual(len(res), 3)
        top_3_names = res.head(3)["Cuisine"].tolist()
        self.assertEqual(top_3_names, ["North Indian", "Chinese", "Fast Food"])
        # Check percentage calculation
        north_indian_pct = res.loc[res["Cuisine"] == "North Indian", "Percentage_of_Total"].iloc[0]
        self.assertAlmostEqual(north_indian_pct, 41.46, delta=0.1)

    def test_top_city_by_restaurant_count(self):
        """Verify Task 2: City with highest restaurant count is New Delhi."""
        res = run_task_2_city_analysis(self.df)
        top_city = res.sort_values(by="Restaurant_Count", ascending=False).iloc[0]
        self.assertEqual(top_city["City"], "New Delhi")
        self.assertEqual(top_city["Restaurant_Count"], 5473)

    def test_price_range_percentages_sum(self):
        """Verify Task 3: Price range distribution sums to 100%."""
        res = run_task_3_price_range_distribution(self.df)
        total_pct = res["Percentage"].sum()
        self.assertAlmostEqual(total_pct, 100.0, delta=0.1)
        self.assertEqual(len(res), 4)

    def test_online_delivery_percentage(self):
        """Verify Task 4: Online delivery percentage and comparison."""
        res = run_task_4_online_delivery(self.df)
        yes_row = res[res["Online_Delivery"] == "Yes"].iloc[0]
        self.assertAlmostEqual(yes_row["Percentage"], 25.66, delta=0.1)
        self.assertEqual(yes_row["Restaurant_Count"], 2451)


if __name__ == "__main__":
    unittest.main()
