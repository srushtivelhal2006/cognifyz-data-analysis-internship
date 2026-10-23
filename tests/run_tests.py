"""
Automated Test Runner for Cognifyz Data Analysis Internship
Discovers and executes all unit and integration test suites.
"""

import unittest
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


def run_all_tests():
    print("=" * 70)
    print(" RUNNING AUTOMATED QUALITY ASSURANCE TEST SUITE")
    print(" Candidate: Srushti Velhal | Cognifyz Data Analysis Internship")
    print("=" * 70)

    loader = unittest.TestLoader()
    suite = loader.discover(start_dir=str(PROJECT_ROOT / "tests"), pattern="test_*.py")

    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    print("\n" + "=" * 70)
    print(f" TESTS RUN: {result.testsRun}")
    print(f" FAILURES:  {len(result.failures)}")
    print(f" ERRORS:    {len(result.errors)}")
    print(f" STATUS:    {'ALL TESTS PASSED SUCCESSFULLY (100% PASS RATE)' if result.wasSuccessful() else 'TEST FAILURES DETECTED'}")
    print("=" * 70)

    return result.wasSuccessful()


if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
