# Cognifyz Data Analysis Internship — Task Execution Plan

**Intern Name:** Srushti Velhal  
**Role:** Data Analysis Intern  
**Organization:** Cognifyz IT Solutions Pvt. Ltd.  
**Project:** Comprehensive Restaurant Data Analysis  
**Dataset:** Zomato Restaurant Dataset (`Dataset .csv` / `Dataset.xlsx`, 9,551 rows, 21 columns)  
**Task Source:** `Data Analysis.pdf` (17 Pages Official Specification)

---

## Executive Summary

The official internship task instruction document (`Data Analysis.pdf`) offers interns the option to complete any 2 of 3 levels. To demonstrate maximum proficiency, depth, and end-to-end analytical capability, **all 3 Levels (comprising all 11 individual tasks and subtasks)** are being fully implemented, executed, verified, and documented.

---

## Complete Task Matrix & Specifications

### LEVEL 1: Baseline Descriptive & Exploratory Analysis

#### Level 1 — Task 1: Top Cuisines
- **PDF Task Description:**
  - Determine the top three most common cuisines in the dataset.
  - Calculate the percentage of restaurants that serve each of the top cuisines.
- **Objective:** Identify dominant cuisine offerings across the restaurant landscape and quantify their market penetration.
- **Required Columns:** `Restaurant ID`, `Cuisines`
- **Analytical Methods & Calculations:**
  1. Clean `Cuisines` column: handle 9 missing values; parse comma-separated multi-cuisine strings (`Cuisines.str.split(', ')`).
  2. Perform frequency counting on both individual individual cuisine occurrences (exploded) and full cuisine combination strings.
  3. Identify top 3 cuisines by frequency.
  4. Formula: $\text{Percentage} = \frac{\text{Number of restaurants serving cuisine}}{\text{Total restaurants}} \times 100\%$.
- **Expected Outputs:**
  - Table: `outputs/tables/level1_task1_top_cuisines.csv` (Cuisine, Count, Percentage).
  - Visualization: `outputs/charts/level1_task1_top_cuisines.png` (Horizontal bar chart with percentage labels).
- **Verification Checklist:**
  - [x] Top three cuisines accurately ranked.
  - [x] Percentages calculated against both valid non-null rows and total dataset rows.
  - [x] Exploded individual cuisine analysis provided alongside whole-string frequencies.

---

#### Level 1 — Task 2: City Analysis
- **PDF Task Description:**
  - Identify the city with the highest number of restaurants in the dataset.
  - Calculate the average rating for restaurants in each city.
  - Determine the city with the highest average rating.
- **Objective:** Examine the geographic concentration of restaurants and compare consumer satisfaction across municipalities.
- **Required Columns:** `Restaurant ID`, `City`, `Aggregate rating`
- **Analytical Methods & Calculations:**
  1. Group by `City`: count total restaurants (`count()`), calculate mean aggregate rating (`mean()`), median rating, and standard deviation.
  2. Filter/handle unrated restaurants (rating = 0.0) where relevant to report both raw city averages and rated-only averages.
  3. Sort by restaurant count descending to identify city with most restaurants.
  4. Sort by average rating descending to identify city with highest average rating (with thresholding on sample size for statistical validity).
- **Expected Outputs:**
  - Table: `outputs/tables/level1_task2_city_analysis.csv` (City, Restaurant Count, Average Rating, Median Rating).
  - Visualizations:
    - `outputs/charts/level1_task2_top_cities_by_restaurants.png` (Top 10 cities by restaurant volume).
    - `outputs/charts/level1_task2_top_cities_by_rating.png` (Top cities by average rating).
- **Verification Checklist:**
  - [x] Top city by count identified with exact integer count.
  - [x] Full city-level average ratings computed.
  - [x] Highest average rating city identified with analytical context on sample size.

---

#### Level 1 — Task 3: Price Range Distribution
- **PDF Task Description:**
  - Create a histogram or bar chart to visualize the distribution of price ranges among the restaurants.
  - Calculate the percentage of restaurants in each price range category.
- **Objective:** Quantify the affordability tiers (1 to 4) of dining establishments and assess market segmentation.
- **Required Columns:** `Restaurant ID`, `Price range`
- **Analytical Methods & Calculations:**
  1. Frequency distribution of `Price range` categories (1 = Budget, 2 = Mid-range, 3 = Upscale, 4 = Fine Dining).
  2. Formula: $\text{Percentage} = \frac{\text{Count in Price Range } i}{\text{Total Restaurants}} \times 100\%$.
  3. Cumulative distribution analysis.
- **Expected Outputs:**
  - Table: `outputs/tables/level1_task3_price_range_distribution.csv` (Price Range, Count, Percentage, Cumulative Percentage).
  - Visualization: `outputs/charts/level1_task3_price_range_distribution.png` (Bar chart with frequency & percentage annotations).
- **Verification Checklist:**
  - [x] Clear bar chart showing counts and percentages.
  - [x] Tabular percentage breakdown for all price categories summing to 100%.

---

#### Level 1 — Task 4: Online Delivery
- **PDF Task Description:**
  - Determine the percentage of restaurants that offer online delivery.
  - Compare the average ratings of restaurants with and without online delivery.
- **Objective:** Evaluate the prevalence of digital ordering fulfillment and its relationship with customer ratings.
- **Required Columns:** `Has Online delivery`, `Aggregate rating`
- **Analytical Methods & Calculations:**
  1. Normalize `Has Online delivery` ('Yes' vs 'No').
  2. Calculate percentage offering online delivery: $\frac{N_{\text{Yes}}}{N_{\text{Total}}} \times 100\%$.
  3. Calculate mean rating for 'Yes' vs 'No' cohorts (both including 0.0 unrated and excluding 0.0 unrated for unbiased assessment).
  4. Perform two-sample independent t-test / Welch's t-test to check statistical significance of difference.
- **Expected Outputs:**
  - Table: `outputs/tables/level1_task4_online_delivery_comparison.csv`.
  - Visualizations:
    - `outputs/charts/level1_task4_online_delivery_percentage.png` (Donut / Pie chart).
    - `outputs/charts/level1_task4_rating_by_online_delivery.png` (Box plot / Violin plot / Bar chart with confidence intervals).
- **Verification Checklist:**
  - [x] Exact percentage of online delivery availability computed.
  - [x] Average rating comparison executed and statistically evaluated.

---

### LEVEL 2: Intermediate Multi-Feature & Geospatial Analysis

#### Level 2 — Task 1: Restaurant Ratings
- **PDF Task Description:**
  - Analyze the distribution of aggregate ratings and determine the most common rating range.
  - Calculate the average number of votes received by restaurants.
- **Objective:** Understand overall consumer rating distributions, identify modes/skewness, and gauge user participation volume.
- **Required Columns:** `Aggregate rating`, `Votes`, `Rating text`, `Rating color`
- **Analytical Methods & Calculations:**
  1. Descriptive statistics for `Aggregate rating` (mean, median, mode, IQR, skewness, kurtosis).
  2. Binning into discrete rating ranges (e.g., 0.0–1.9, 2.0–2.4, 2.5–2.9, 3.0–3.4, 3.5–3.9, 4.0–4.4, 4.5–5.0) and finding modal bin.
  3. Analysis of the zero-rating anomaly (unrated cohort).
  4. Calculation of mean and median of `Votes`.
- **Expected Outputs:**
  - Table: `outputs/tables/level2_task1_rating_distribution.csv`.
  - Visualizations:
    - `outputs/charts/level2_task1_rating_histogram.png` (KDE + Histogram of Aggregate Ratings).
    - `outputs/charts/level2_task1_rating_ranges.png` (Binned rating ranges bar chart).
- **Verification Checklist:**
  - [x] Continuous and binned rating distributions visualized.
  - [x] Most common rating range identified.
  - [x] Average votes calculated and contextualized against median votes.

---

#### Level 2 — Task 2: Cuisine Combination
- **PDF Task Description:**
  - Identify the most common combinations of cuisines in the dataset.
  - Determine if certain cuisine combinations tend to have higher ratings.
- **Objective:** Identify multi-cuisine offerings and discover whether diverse gastronomic combinations command premium ratings.
- **Required Columns:** `Cuisines`, `Aggregate rating`
- **Analytical Methods & Calculations:**
  1. Filter out single-cuisine entries to focus strictly on multi-cuisine combinations (or analyze overall combinations).
  2. Sort cuisine tokens alphabetically within each combination to normalize order (e.g. "Chinese, North Indian" vs "North Indian, Chinese").
  3. Identify top 10 most frequent cuisine combinations.
  4. Calculate mean, median, count, and standard deviation of ratings for top combinations.
  5. Minimum thresholding ($N \ge 10$) to find highest-rated combinations with statistical reliability.
- **Expected Outputs:**
  - Table: `outputs/tables/level2_task2_top_cuisine_combinations.csv`.
  - Visualizations:
    - `outputs/charts/level2_task2_common_cuisine_combinations.png` (Top combinations frequency).
    - `outputs/charts/level2_task2_combination_ratings.png` (Rating comparisons of frequent combinations).
- **Verification Checklist:**
  - [x] Order-normalized cuisine combinations identified.
  - [x] Rating differential analyzed between single vs multi-cuisine and specific combinations.

---

#### Level 2 — Task 3: Geographic Analysis
- **PDF Task Description:**
  - Plot the locations of restaurants on a map using longitude and latitude coordinates.
  - Identify any patterns or clusters of restaurants in specific areas.
- **Objective:** Map spatial density, coordinates, clusters, and global distribution of restaurants.
- **Required Columns:** `Longitude`, `Latitude`, `City`, `Country Code`, `Restaurant Name`
- **Analytical Methods & Calculations:**
  1. Inspect coordinate distributions and filter invalid/zero coordinates (0, 0 anomalies).
  2. Global scatter plot by coordinates colored by Country / City cluster.
  3. In-depth regional clustering analysis for the dominant market (India / Delhi NCR: New Delhi, Gurgaon, Noida) using 2D KDE density / Hexbin plots and spatial scatter plots.
  4. Cluster detection via spatial bounding and density hotspots.
- **Expected Outputs:**
  - Table: `outputs/tables/level2_task3_geographic_clusters.csv` (Cluster coordinates, bounding boxes, restaurant density).
  - Visualizations:
    - `outputs/charts/level2_task3_global_restaurant_distribution.png` (Global geospatial plot).
    - `outputs/charts/level2_task3_delhi_ncr_density_cluster.png` (Detailed cluster map of primary restaurant hub).
- **Verification Checklist:**
  - [x] Longitude and latitude mapped accurately without coordinate inversion.
  - [x] Clear clusters and density hotspots documented.

---

#### Level 2 — Task 4: Restaurant Chains
- **PDF Task Description:**
  - Identify if there are any restaurant chains present in the dataset.
  - Analyze the ratings and popularity of different restaurant chains.
- **Objective:** Identify multi-outlet brand footprints (chains) and assess their aggregate ratings, outlet counts, and total votes.
- **Required Columns:** `Restaurant Name`, `Aggregate rating`, `Votes`, `City`
- **Analytical Methods & Calculations:**
  1. Define a restaurant chain as an entity with `count(Restaurant Name) > 1` (or $\ge 2$ locations).
  2. Aggregate by `Restaurant Name`: outlet count, mean aggregate rating, median rating, total votes, average votes per outlet, city span.
  3. Rank chains by outlet presence (scale) vs popularity (total votes) vs quality (average rating).
- **Expected Outputs:**
  - Table: `outputs/tables/level2_task4_restaurant_chains.csv`.
  - Visualizations:
    - `outputs/charts/level2_task4_top_chains_by_outlets.png` (Chains with most locations).
    - `outputs/charts/level2_task4_chain_ratings_vs_votes.png` (Scatter/bubble plot of chain scale, votes, and ratings).
- **Verification Checklist:**
  - [x] Multi-location restaurant chains accurately identified.
  - [x] Cross-chain rating and popularity metrics computed and compared against independent establishments.

---

### LEVEL 3: Advanced Text, Correlation, & Multivariate Service Analysis

#### Level 3 — Task 1: Restaurant Reviews
- **PDF Task Description:**
  - Analyze the text reviews to identify the most common positive and negative keywords.
  - Calculate the average length of reviews and explore if there is a relationship between review length and rating.
- **Objective:** Perform Natural Language Processing (NLP) / text mining on review descriptors, extract keywords by sentiment category, compute character and token lengths, and correlate review length with ratings.
- **Required Columns:** `Rating text`, `Aggregate rating`, `Rating color`
- **Analytical Methods & Calculations:**
  1. Dataset inspection note: In this standard Cognifyz dataset, customer review sentiment is encapsulated in `Rating text` ('Excellent', 'Very Good', 'Good', 'Average', 'Poor', 'Not rated').
  2. Keyword extraction & n-gram frequency across positive cohorts ('Excellent', 'Very Good', 'Good') vs negative cohorts ('Poor', 'Average').
  3. Feature engineering: Review character length (`len(text)`) and word count (`len(text.split())`).
  4. Calculate mean review length across each rating score and sentiment bucket.
  5. Correlation analysis (Pearson $r$ and Spearman $\rho$) between review length and `Aggregate rating`.
- **Expected Outputs:**
  - Table: `outputs/tables/level3_task1_review_text_analysis.csv`.
  - Visualizations:
    - `outputs/charts/level3_task1_keyword_frequencies.png` (Positive vs Negative keywords).
    - `outputs/charts/level3_task1_review_length_vs_rating.png` (Review length by rating category).
- **Verification Checklist:**
  - [x] Most common keywords extracted for positive and negative review tiers.
  - [x] Average length metrics computed.
  - [x] Correlation between length and rating statistically evaluated.

---

#### Level 3 — Task 2: Votes Analysis
- **PDF Task Description:**
  - Identify the restaurants with the highest and lowest number of votes.
  - Analyze if there is a correlation between the number of votes and the rating of a restaurant.
- **Objective:** Detect engagement extremes (highest/lowest voted restaurants) and evaluate the relationship between consumer engagement volume and satisfaction ratings.
- **Required Columns:** `Restaurant Name`, `Votes`, `Aggregate rating`, `City`, `Cuisines`
- **Analytical Methods & Calculations:**
  1. Identify top 10 restaurants with highest votes.
  2. Identify restaurants with lowest votes (including zero votes) and characterize this group.
  3. Compute parametric (Pearson) and non-parametric (Spearman rank) correlation coefficients between `Votes` and `Aggregate rating` (both overall and for rated restaurants $rating > 0$).
  4. Perform linear/polynomial regression modeling to fit trendline.
- **Expected Outputs:**
  - Table: `outputs/tables/level3_task2_extreme_votes.csv` (Highest and lowest voted restaurants).
  - Visualizations:
    - `outputs/charts/level3_task2_top_voted_restaurants.png` (Bar chart of top voted venues).
    - `outputs/charts/level3_task2_votes_vs_rating_correlation.png` (Scatter plot with regression trendline and log-scale votes).
- **Verification Checklist:**
  - [x] Highest and lowest voted restaurants clearly identified with metadata.
  - [x] Pearson and Spearman correlation coefficients calculated and interpreted.

---

#### Level 3 — Task 3: Price Range vs. Online Delivery and Table Booking
- **PDF Task Description:**
  - Analyze if there is a relationship between the price range and the availability of online delivery and table booking.
  - Determine if higher-priced restaurants are more likely to offer these services.
- **Objective:** Evaluate how dining service offerings (table reservations and online ordering) vary across price tiers.
- **Required Columns:** `Price range`, `Has Online delivery`, `Has Table booking`
- **Analytical Methods & Calculations:**
  1. Cross-tabulation (`pd.crosstab`) of `Price range` vs `Has Online delivery` and `Price range` vs `Has Table booking`.
  2. Percentage availability calculation within each price tier:
     $$\% \text{Service in Tier } i = \frac{N_{\text{Tier } i, \text{ Yes}}}{N_{\text{Tier } i, \text{ Total}}} \times 100\%$$
  3. Chi-square test of independence ($\chi^2$) and Cramér's $V$ effect size for statistical dependency.
  4. Trend evaluation: Does probability increase monotonically with price tier?
- **Expected Outputs:**
  - Table: `outputs/tables/level3_task3_services_by_price_range.csv`.
  - Visualizations:
    - `outputs/charts/level3_task3_services_by_price_range.png` (Grouped bar chart showing service adoption by price range).
    - `outputs/charts/level3_task3_service_heatmap.png` (Adoption percentage heatmap).
- **Verification Checklist:**
  - [x] Cross-tabulations and percentage adoption rates calculated across all price tiers.
  - [x] Definitive answer provided on whether higher-priced restaurants are more likely to offer online delivery vs table booking.

---

## Project Structure & Architecture

```
cognifyz-data-analysis-internship/
│
├── Data Analysis.pdf                   # Official internship task document (original)
├── Dataset .csv                        # Official internship dataset (original, untouched)
├── README.md                           # Master project documentation & guide
├── TASK_PLAN.md                        # Formal analytical task plan & specifications
├── FINAL_CHECKLIST.md                  # Requirement-to-verification traceability matrix
├── requirements.txt                    # Project dependencies
├── .gitignore                          # Standard Python / data gitignore
├── main.py                             # Master pipeline runner
│
├── data/
│   └── processed/
│       └── cleaned_dataset.csv         # Cleaned, standardized working dataset
│
├── src/
│   ├── __init__.py
│   ├── data_loader.py                  # Robust data discovery, loading, and type enforcement
│   ├── data_cleaner.py                 # Imputation, standardization, and feature engineering
│   └── visualization_utils.py          # Unified styling, palette, and export utilities
│
├── tasks/
│   ├── __init__.py
│   ├── level_1.py                      # Executable script for Level 1 (Tasks 1-4)
│   ├── level_2.py                      # Executable script for Level 2 (Tasks 1-4)
│   └── level_3.py                      # Executable script for Level 3 (Tasks 1-3)
│
├── notebooks/
│   ├── level_1_analysis.ipynb          # Interactive Jupyter Notebook for Level 1
│   ├── level_2_analysis.ipynb          # Interactive Jupyter Notebook for Level 2
│   └── level_3_analysis.ipynb          # Interactive Jupyter Notebook for Level 3
│
├── outputs/
│   ├── charts/                         # High-resolution (300 DPI) publication-ready plots
│   └── tables/                         # CSV and summary tables for every task
│
├── documentation/
│   ├── dataset_overview.md             # Data dictionary, summary stats, data quality audit
│   ├── methodology.md                  # Mathematical formulas, statistical tests, pipeline design
│   └── project_report.md               # Formal internship submission report by Srushti Velhal
│
├── tests/
│   ├── __init__.py
│   ├── test_data_loader.py             # Data loading and integrity unit tests
│   ├── test_level_1.py                 # Level 1 calculation and output tests
│   ├── test_level_2.py                 # Level 2 calculation and output tests
│   └── test_level_3.py                 # Level 3 calculation and output tests
│
└── submission/                         # Packaging staging area
```

---

## Quality & Verification Strategy

1. **Deterministic Execution:** Seeded operations, floating point rounding consistency (`.round(4)`), and strict null handling.
2. **Double Verification:** Automated test suite (`pytest`) executing unit and property tests on every computed metric.
3. **Data Integrity Guarantee:** Zero alteration to `Dataset .csv` or `Data Analysis.pdf`. All modifications take place in-memory or on working copies in `data/processed/`.
4. **Professional Deliverables:** Clear axes, legends, annotations, consistent typography, and executive-ready tables.
