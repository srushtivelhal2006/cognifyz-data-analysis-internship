"""
Master Pipeline Runner for Cognifyz Data Analysis Internship
Author: Srushti Velhal
Role: Data Analysis Intern
Organization: Cognifyz IT Solutions Pvt. Ltd.

This script executes all tasks across Level 1, Level 2, and Level 3,
generates all publication-ready charts and tables, and validates deliverables.
"""

from pathlib import Path
import sys
import time

PROJECT_ROOT = Path(__file__).resolve().parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.data_loader import find_dataset_file, load_raw_dataset
from src.data_cleaner import clean_dataset, get_cleaned_data
from tasks.level_1 import run_all_level_1
from tasks.level_2 import run_all_level_2
from tasks.level_3 import run_all_level_3


def main():
    start_time = time.time()
    print("=" * 75)
    print(" COGNIFYZ IT SOLUTIONS - DATA ANALYSIS INTERNSHIP")
    print(" MASTER PIPELINE EXECUTION")
    print(" Candidate: Srushti Velhal | Role: Data Analysis Intern")
    print("=" * 75)

    # 1. Verification of Data File
    print("\n[Step 1/5] Verifying Dataset File Integrity...")
    dataset_file = find_dataset_file()
    print(f"  --> Dataset located at: {dataset_file}")
    df_raw = load_raw_dataset(dataset_file)
    print(f"  --> Successfully loaded raw dataset: {df_raw.shape[0]:,} rows, {df_raw.shape[1]} columns.")

    # 2. Cleaning and Feature Engineering
    print("\n[Step 2/5] Cleaning Data & Feature Engineering...")
    df_clean = clean_dataset(df_raw)
    processed_path = PROJECT_ROOT / "data" / "processed" / "cleaned_dataset.csv"
    processed_path.parent.mkdir(parents=True, exist_ok=True)
    df_clean.to_csv(processed_path, index=False)
    print(f"  --> Saved cleaned dataset to: {processed_path}")

    # 3. Execution of Level 1
    print("\n[Step 3/5] Executing Level 1 (Tasks 1 - 4)...")
    res_l1 = run_all_level_1()

    # 4. Execution of Level 2
    print("\n[Step 4/5] Executing Level 2 (Tasks 1 - 4)...")
    res_l2 = run_all_level_2()

    # 5. Execution of Level 3
    print("\n[Step 5/5] Executing Level 3 (Tasks 1 - 3)...")
    res_l3 = run_all_level_3()

    # Verification of Generated Artifacts
    print("\n" + "=" * 75)
    print(" VERIFICATION OF DELIVERABLES")
    print("=" * 75)

    expected_tables = [
        "level1_task1_top_cuisines.csv",
        "level1_task2_city_analysis.csv",
        "level1_task3_price_range_distribution.csv",
        "level1_task4_online_delivery_comparison.csv",
        "level2_task1_rating_distribution.csv",
        "level2_task2_top_cuisine_combinations.csv",
        "level2_task3_geographic_clusters.csv",
        "level2_task4_restaurant_chains.csv",
        "level3_task1_review_text_analysis.csv",
        "level3_task2_extreme_votes.csv",
        "level3_task3_services_by_price_range.csv",
    ]

    expected_charts = [
        "level1_task1_top_cuisines.png",
        "level1_task2_top_cities_by_restaurants.png",
        "level1_task2_top_cities_by_rating.png",
        "level1_task3_price_range_distribution.png",
        "level1_task4_online_delivery_percentage.png",
        "level1_task4_rating_by_online_delivery.png",
        "level2_task1_rating_histogram.png",
        "level2_task1_rating_ranges.png",
        "level2_task2_common_cuisine_combinations.png",
        "level2_task2_combination_ratings.png",
        "level2_task3_global_restaurant_distribution.png",
        "level2_task3_delhi_ncr_density_cluster.png",
        "level2_task4_top_chains_by_outlets.png",
        "level2_task4_chain_ratings_vs_votes.png",
        "level3_task1_keyword_frequencies.png",
        "level3_task1_review_length_vs_rating.png",
        "level3_task2_top_voted_restaurants.png",
        "level3_task2_votes_vs_rating_correlation.png",
        "level3_task3_services_by_price_range.png",
        "level3_task3_service_heatmap.png",
    ]

    tables_dir = PROJECT_ROOT / "outputs" / "tables"
    charts_dir = PROJECT_ROOT / "outputs" / "charts"

    all_tables_present = True
    print("\nVerifying Output Tables:")
    for t in expected_tables:
        p = tables_dir / t
        status = "EXISTS" if p.exists() else "MISSING"
        if not p.exists():
            all_tables_present = False
        print(f"  [{status}] {t} ({p.stat().st_size:,} bytes)" if p.exists() else f"  [{status}] {t}")

    all_charts_present = True
    print("\nVerifying Output Charts:")
    for c in expected_charts:
        p = charts_dir / c
        status = "EXISTS" if p.exists() else "MISSING"
        if not p.exists():
            all_charts_present = False
        print(f"  [{status}] {c} ({p.stat().st_size:,} bytes)" if p.exists() else f"  [{status}] {c}")

    elapsed = time.time() - start_time
    print("\n" + "=" * 75)
    print(f" PIPELINE COMPLETE in {elapsed:.2f} seconds")
    print(f" Status: {'ALL DELIVERABLES VERIFIED AND COMPLETE' if (all_tables_present and all_charts_present) else 'SOME DELIVERABLES ARE MISSING'}")
    print("=" * 75)


if __name__ == "__main__":
    main()
