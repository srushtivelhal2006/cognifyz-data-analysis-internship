"""
Unit Tests for Level 3 Analysis
Validates calculations and outputs for Tasks 1-3.
"""

import unittest
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.data_cleaner import clean_dataset
from tasks.level_3 import (
    run_task_1_restaurant_reviews,
    run_task_2_votes_analysis,
    run_task_3_price_vs_services,
)


class TestLevel3(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.df = clean_dataset()

    def test_review_keywords_and_categories(self):
        """Verify Task 1: Review text category analysis and length metrics."""
        res = run_task_1_restaurant_reviews(self.df)
        self.assertEqual(len(res), 6)
        categories = res["Rating text"].tolist()
        for cat in ["Excellent", "Very Good", "Good", "Average", "Poor", "Not rated"]:
            self.assertIn(cat, categories)

    def test_extreme_votes_identification(self):
        """Verify Task 2: Extreme votes identification."""
        res = run_task_2_votes_analysis(self.df)
        top_voted = res[res["Category"] == "Highest Voted"].iloc[0]
        self.assertEqual(top_voted["Restaurant Name"], "Toit")
        self.assertEqual(top_voted["Votes"], 10934)
        lowest_voted = res[res["Category"] == "Lowest Voted"].iloc[0]
        self.assertEqual(lowest_voted["Votes"], 0)

    def test_price_range_vs_services(self):
        """Verify Task 3: Price range vs online delivery & table booking."""
        res = run_task_3_price_vs_services(self.df)
        self.assertEqual(len(res), 4)

        # Check table booking monotonicity
        tb_tier1 = res.loc[res["Price_Range"] == 1, "Table_Booking_Pct"].iloc[0]
        tb_tier4 = res.loc[res["Price_Range"] == 4, "Table_Booking_Pct"].iloc[0]
        self.assertLess(tb_tier1, 1.0)
        self.assertGreater(tb_tier4, 40.0)

        # Check online delivery peak at tier 2
        od_tier2 = res.loc[res["Price_Range"] == 2, "Online_Delivery_Pct"].iloc[0]
        od_tier4 = res.loc[res["Price_Range"] == 4, "Online_Delivery_Pct"].iloc[0]
        self.assertGreater(od_tier2, od_tier4)


if __name__ == "__main__":
    unittest.main()
