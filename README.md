# Cognifyz Data Analysis Internship — Complete Project

**Intern Name:** Srushti Velhal  
**Role:** Data Analysis Intern  
**Organization:** Cognifyz IT Solutions Pvt. Ltd.  
**Domain:** Data Analytics & Business Intelligence  
**Dataset:** Zomato Global Restaurant Intelligence Dataset (9,551 records, 21 attributes)  

---

## 📌 Project Overview

This repository contains the complete, autonomous implementation of the **Cognifyz IT Solutions Data Analysis Internship**. 

While the official instructions (`Data Analysis.pdf`) allow interns to complete any 2 of the 3 levels, **this project implements, executes, verifies, and documents all 3 Levels and all 11 assigned tasks and subtasks** to demonstrate exhaustive analytical depth, statistical rigor, and engineering quality.

---

## 🎯 Task-Wise Overview & Summary

| Level | Task | Task Name | Key Objectives | Output Table | Primary Visualizations |
| :---: | :---: | :--- | :--- | :--- | :--- |
| **1** | **1** | **Top Cuisines** | Determine top 3 cuisines; calculate restaurant percentages | `level1_task1_top_cuisines.csv` | `level1_task1_top_cuisines.png` |
| **1** | **2** | **City Analysis** | City with highest restaurants; city average ratings; top rated city | `level1_task2_city_analysis.csv` | `level1_task2_top_cities_by_restaurants.png`, `..._by_rating.png` |
| **1** | **3** | **Price Range Distribution** | Visualize price tiers (1-4); calculate percentage breakdown | `level1_task3_price_range_distribution.csv` | `level1_task3_price_range_distribution.png` |
| **1** | **4** | **Online Delivery** | % offering online delivery; compare average ratings with/without | `level1_task4_online_delivery_comparison.csv` | `level1_task4_online_delivery_percentage.png`, `..._by_online_delivery.png` |
| **2** | **1** | **Restaurant Ratings** | Aggregate rating distribution; modal rating range; average votes | `level2_task1_rating_distribution.csv` | `level2_task1_rating_histogram.png`, `..._rating_ranges.png` |
| **2** | **2** | **Cuisine Combination** | Most common multi-cuisines; ratings across combinations | `level2_task2_top_cuisine_combinations.csv` | `level2_task2_common_cuisine_combinations.png`, `..._combination_ratings.png` |
| **2** | **3** | **Geographic Analysis** | Map coordinates (lat/long); detect spatial clusters & density | `level2_task3_geographic_clusters.csv` | `level2_task3_global_restaurant_distribution.png`, `..._delhi_ncr_density_cluster.png` |
| **2** | **4** | **Restaurant Chains** | Identify brand chains ($\ge 2$ outlets); compare ratings & votes | `level2_task4_restaurant_chains.csv` | `level2_task4_top_chains_by_outlets.png`, `..._chain_ratings_vs_votes.png` |
| **3** | **1** | **Restaurant Reviews** | Positive/negative keywords in review text; review length vs rating | `level3_task1_review_text_analysis.csv` | `level3_task1_keyword_frequencies.png`, `..._review_length_vs_rating.png` |
| **3** | **2** | **Votes Analysis** | Venues with highest/lowest votes; correlation between votes & rating | `level3_task2_extreme_votes.csv` | `level3_task2_top_voted_restaurants.png`, `..._votes_vs_rating_correlation.png` |
| **3** | **3** | **Price Range vs Services** | Price range vs Online Delivery & Table Booking; Chi-square tests | `level3_task3_services_by_price_range.csv` | `level3_task3_services_by_price_range.png`, `..._service_heatmap.png` |

---

## 📊 Key Analytical Findings

1. **Top Cuisines:** **North Indian** ranks #1 ($41.46\%$ market penetration, 3,960 restaurants), followed by **Chinese** ($28.64\%$, 2,735 restaurants) and **Fast Food** ($20.79\%$, 1,986 restaurants).
2. **City Dominance:** **New Delhi** has the highest volume with **5,473 restaurants** ($57.30\%$ of the entire global dataset).
3. **Price Affordability:** Over **$79.1\%$** of restaurants fall into Budget (Tier 1: $46.53\%$) and Mid-range (Tier 2: $32.59\%$) categories.
4. **Online Delivery Impact:** $25.66\%$ of restaurants offer online delivery. While overall mean rating appears higher for delivery ($3.25$ vs $2.47$), this is driven by unrated ($0.0$) restaurants lacking delivery. Among actively rated restaurants, non-delivery venues achieve $3.47$ vs $3.38$ for delivery venues.
5. **Rating Concentration:** The modal rating range for active restaurants is **3.0 to 3.4** ($26.07\%$ of total, $33.64\%$ of rated). Mean votes per restaurant is **156.91** (median **31.0**).
6. **Cuisine Synergies:** The most common multi-cuisine combination is *Chinese, North Indian* (616 venues), but specialized international combinations (*Cafe, Continental, Italian* [4.11] and *Japanese, Sushi* [4.06]) command significantly higher ratings.
7. **Brand Chains:** Identified **734 chains** with $\ge 2$ outlets (2,839 outlets total). **Cafe Coffee Day** has the largest outlet footprint (83 outlets), while **Barbeque Nation** commands the highest total consumer popularity (28,142 votes across 26 outlets, rating 4.35).
8. **Votes & Rating Correlation:** A statistically significant positive correlation exists between consumer votes and aggregate ratings ($\text{Spearman } \rho = 0.8462$ overall, $\rho = 0.6821$ for rated venues, $p < 10^{-200}$).
9. **Services vs Price Range:**
   - **Table Booking:** Strongly increases with price tier ($0.02\%$ in Tier 1 $\rightarrow 46.76\%$ in Tier 4; $\chi^2 = 2821.58, p < 10^{-300}$, Cramér's $V = 0.5435$).
   - **Online Delivery:** Peaks in Mid-range ($41.31\%$ in Tier 2) and drops to its lowest in Fine Dining ($9.04\%$ in Tier 4; $\chi^2 = 721.38, p < 10^{-155}$).

---

## 🛠️ Technologies & Libraries

- **Language:** Python 3.10+ (tested on Python 3.13)
- **Data Engineering:** Pandas, NumPy
- **Visualizations:** Matplotlib, Seaborn
- **Statistical Testing:** SciPy (Stats module)
- **Quality Assurance:** Python Unittest (19 automated tests, 100% pass)
- **Notebooks:** Jupyter (`.ipynb` standard schema)

---

## 📁 Project Directory Structure

```
cognifyz-data-analysis-internship/
├── Data Analysis.pdf                   # Official internship task instructions
├── Dataset .csv                        # Original internship dataset (read-only, preserved)
├── README.md                           # Master project guide and findings summary
├── TASK_PLAN.md                        # Formal analytical task plan & specifications
├── FINAL_CHECKLIST.md                  # Requirement-to-verification traceability matrix
├── requirements.txt                    # Project dependencies
├── .gitignore                          # Standard Python / data gitignore
├── main.py                             # Master pipeline runner
│
├── data/
│   └── processed/
│       └── cleaned_dataset.csv         # Standardized, processed working dataset
│
├── src/
│   ├── __init__.py
│   ├── data_loader.py                  # Robust dataset loading & verification
│   ├── data_cleaner.py                 # Imputation & feature engineering
│   ├── visualization_utils.py          # Unified visual styles, themes, and exports
│   └── generate_notebooks.py           # Programmatic Jupyter Notebook builder
│
├── tasks/
│   ├── __init__.py
│   ├── level_1.py                      # Executable script for Level 1 (Tasks 1-4)
│   ├── level_2.py                      # Executable script for Level 2 (Tasks 1-4)
│   └── level_3.py                      # Executable script for Level 3 (Tasks 1-3)
│
├── notebooks/
│   ├── level_1_analysis.ipynb          # Interactive notebook for Level 1
│   ├── level_2_analysis.ipynb          # Interactive notebook for Level 2
│   └── level_3_analysis.ipynb          # Interactive notebook for Level 3
│
├── outputs/
│   ├── charts/                         # 20 publication-quality charts (300 DPI)
│   └── tables/                         # 11 CSV analytical result tables
│
├── documentation/
│   ├── dataset_overview.md             # Data dictionary, summary stats, data quality audit
│   ├── methodology.md                  # Formulas, statistical tests, pipeline architecture
│   └── project_report.md               # Formal internship submission report by Srushti Velhal
│
├── tests/
│   ├── __init__.py
│   ├── test_data_loader.py             # Data loading and schema integrity tests
│   ├── test_data_cleaner.py            # Feature engineering and cleaning tests
│   ├── test_level_1.py                 # Level 1 calculation and output tests
│   ├── test_level_2.py                 # Level 2 calculation and output tests
│   ├── test_level_3.py                 # Level 3 calculation and output tests
│   └── run_tests.py                    # Automated test runner (19 tests, 100% pass)
│
├── submission/                         # Packaging workspace
└── Srushti_Velhal_Cognifyz_Data_Analysis_Internship.zip  # Final submission package
```

---

## 🚀 Installation & Execution Guide

### 1. Prerequisites
Ensure Python 3.10 or higher is installed on your computer.

### 2. Install Required Dependencies
Open terminal or PowerShell in the project directory and run:
```bash
pip install -r requirements.txt
```

### 3. Run the Complete Master Pipeline
To execute all tasks across Level 1, 2, and 3, generate all 11 tables and 20 charts, and verify deliverables:
```bash
python main.py
```

### 4. Run Individual Level Scripts
You can also run any specific level independently:
```bash
python tasks/level_1.py
python tasks/level_2.py
python tasks/level_3.py
```

### 5. Run the Automated Quality Assurance Test Suite
To execute the comprehensive test suite and verify calculation accuracy:
```bash
python tests/run_tests.py
```

---

## 📦 Submission Deliverable

The complete, verified submission archive is saved at the root of the project:
`Srushti_Velhal_Cognifyz_Data_Analysis_Internship.zip`
