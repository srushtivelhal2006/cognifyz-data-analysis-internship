# Dataset Overview & Data Quality Assessment

**Intern Name:** Srushti Velhal  
**Role:** Data Analysis Intern  
**Organization:** Cognifyz IT Solutions Pvt. Ltd.  
**Dataset Name:** Zomato Global Restaurant Intelligence Dataset  
**Primary Source File:** `Dataset .csv` (with identical structure to `Dataset.xlsx`)  
**Assessment Date:** October 2026  

---

## 1. Dataset Dimensions & General Metadata

| Attribute | Specification |
| :--- | :--- |
| **Total Records (Rows)** | 9,551 restaurants |
| **Total Features (Columns)** | 21 attributes |
| **Unique Restaurant IDs** | 9,551 (100% unique primary key) |
| **Unique Restaurant Names** | 7,446 (identifies franchise / chain presence) |
| **Geographic Coverage** | 141 distinct cities across 15 countries |
| **Currencies Represented** | 12 distinct international currencies |
| **File Format & Encoding** | CSV, UTF-8 formatted tabular data |
| **Duplicate Records** | Exactly 0 duplicate rows |

---

## 2. Comprehensive Data Dictionary

| # | Column Name | Raw Dtype | Logical Type | Non-Null Count | Null Count | Description & Value Domain | Sample Values |
|---|---|---|---|---|---|---|---|
| 0 | `Restaurant ID` | `int64` | Identifier | 9,551 | 0 | Unique internal identifier for each restaurant record | `6317637`, `6304287` |
| 1 | `Restaurant Name` | `object` | Categorical / Text | 9,551 | 0 | Commercial brand or trade name of the establishment | `Le Petit Souffle`, `Domino's Pizza` |
| 2 | `Country Code` | `int64` | Categorical / Code | 9,551 | 0 | Numerical ISO country mapping code (1: India, 216: USA, etc.) | `1`, `216`, `14` |
| 3 | `City` | `object` | Categorical | 9,551 | 0 | Municipality/City where the restaurant operates | `New Delhi`, `Gurgaon`, `Noida` |
| 4 | `Address` | `object` | Text | 9,551 | 0 | Physical street address of the establishment | `Third Floor, Century City Mall...` |
| 5 | `Locality` | `object` | Categorical | 9,551 | 0 | Neighborhood, district, or sub-locality | `Connaught Place`, `Poblacion` |
| 6 | `Locality Verbose` | `object` | Text | 9,551 | 0 | Verbose locality combining neighborhood and city | `Connaught Place, New Delhi` |
| 7 | `Longitude` | `float64` | Spatial Coordinate | 9,551 | 0 | Geographic longitude in decimal degrees (-180 to +180) | `121.027535`, `77.2195` |
| 8 | `Latitude` | `float64` | Spatial Coordinate | 9,551 | 0 | Geographic latitude in decimal degrees (-90 to +90) | `14.565443`, `28.6328` |
| 9 | `Cuisines` | `object` | Comma-Separated List | 9,542 | 9 | Culinary specialties and food styles offered | `French, Japanese, Desserts` |
| 10 | `Average Cost for two` | `int64` | Numeric (Continuous) | 9,551 | 0 | Estimated cost for a meal for two in local currency | `1100`, `1200`, `500` |
| 11 | `Currency` | `object` | Categorical | 9,551 | 0 | Currency denomination of cost metrics | `Indian Rupees(Rs.)`, `Dollar($)` |
| 12 | `Has Table booking` | `object` | Boolean Flag ('Yes'/'No') | 9,551 | 0 | Indicates if table reservation is supported | `Yes`, `No` |
| 13 | `Has Online delivery` | `object` | Boolean Flag ('Yes'/'No') | 9,551 | 0 | Indicates if digital online delivery is supported | `Yes`, `No` |
| 14 | `Is delivering now` | `object` | Boolean Flag ('Yes'/'No') | 9,551 | 0 | Operational indicator for active delivery at scrape time | `No`, `Yes` |
| 15 | `Switch to order menu`| `object` | Boolean Flag ('Yes'/'No') | 9,551 | 0 | UI toggle indicator for digital ordering interface | `No` |
| 16 | `Price range` | `int64` | Ordinal (1 to 4) | 9,551 | 0 | Price category tier: 1 (Budget) to 4 (Luxury / Fine Dining) | `1`, `2`, `3`, `4` |
| 17 | `Aggregate rating` | `float64` | Numeric (Continuous) | 9,551 | 0 | Aggregate customer satisfaction rating (0.0 to 5.0) | `4.8`, `3.7`, `0.0` |
| 18 | `Rating color` | `object` | Categorical | 9,551 | 0 | UI color indicator corresponding to rating performance tier | `Dark Green`, `Green`, `Yellow` |
| 19 | `Rating text` | `object` | Categorical / Text | 9,551 | 0 | Qualitative textual rating band | `Excellent`, `Very Good`, `Average` |
| 20 | `Votes` | `int64` | Numeric (Discrete Count)| 9,551 | 0 | Total number of consumer votes submitted for the venue | `314`, `591`, `0` |

---

## 3. Data Quality Audit & Hygiene Checks

### 3.1 Missing Value Analysis
- **`Cuisines` column:** Exactly **9 missing records** ($0.094\%$ of the total dataset).
  - *Treatment:* Imputed with string `'Unknown'` / `'Not Specified'` for baseline multi-column grouping; dropped or filtered specifically during cuisine-specific decomposition tasks to prevent bias.
- **All other 20 features:** Exactly **0 missing values** ($100.0\%$ complete).

### 3.2 Duplicate Record Audit
- A full-row uniqueness check (`df.duplicated().sum()`) returned `0`.
- Primary key check on `Restaurant ID`: `df['Restaurant ID'].nunique() == 9551`, confirming strict entity integrity.

### 3.3 Zero-Rating Anomaly (The Unrated Segment)
- Exactly **2,148 restaurants** ($22.49\%$ of the dataset) have an `Aggregate rating` of `0.0`.
- All 2,148 records have `Rating text == 'Not rated'` and `Rating color == 'White'`.
- Over $50\%$ of these unrated restaurants also have `Votes == 0`.
- *Analytical Protocol:*
  - For baseline population distributions, the full 9,551 cohort is retained to preserve population veracity.
  - When evaluating true satisfaction, rating averages, and rating correlations, dual reporting is provided:
    1. Overall cohort (including unrated $0.0$).
    2. Active rated cohort ($Aggregate\ rating > 0.0$, $N = 7,403$).

### 3.4 Spatial Coordinate Validation
- `Longitude` spans from $-157.9485$ to $+174.8321$.
- `Latitude` spans from $-41.3304$ to $+55.9770$.
- A subset of records ($498$ entries) possess $(0.0, 0.0)$ coordinates representing unmapped null coordinates.
- *Treatment:* Coordinate pairs at $(0.0, 0.0)$ are excluded during geospatial plotting and spatial clustering to prevent distortion of continental density.

---

## 4. Summary Statistics of Core Numerical Variables

| Metric | Aggregate Rating (All) | Aggregate Rating (Rated > 0) | Votes | Average Cost for Two | Price Range |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Count** | 9,551 | 7,403 | 9,551 | 9,551 | 9,551 |
| **Mean** | 2.6664 | 3.4380 | 156.91 | 1,199.21 | 1.8048 |
| **Standard Dev.** | 1.6675 | 0.4497 | 430.17 | 16,121.18 | 0.9056 |
| **Minimum** | 0.0000 | 1.8000 | 0 | 0 | 1 |
| **25th Percentile (Q1)**| 2.5000 | 3.2000 | 5 | 250 | 1 |
| **50th Percentile (Median)**| 3.2000 | 3.5000 | 31 | 400 | 2 |
| **75th Percentile (Q3)**| 3.7000 | 3.7000 | 131 | 700 | 2 |
| **Maximum** | 4.9000 | 4.9000 | 10,934 | 800,000 | 4 |

*Note on Average Cost for Two:* The massive maximum ($800,000$) arises because currency denominations vary across nations (e.g. Indonesian Rupiah, where IDR 800,000 is approximately USD $50$). Therefore, cross-country monetary comparisons must be conditioned by `Currency` or standardized.

---

## 5. Categorical Feature Distributions

### 5.1 Price Range Distribution
- **Tier 1 (Budget):** 4,444 restaurants ($46.53\%$)
- **Tier 2 (Mid-Range):** 3,113 restaurants ($32.59\%$)
- **Tier 3 (Upscale):** 1,408 restaurants ($14.74\%$)
- **Tier 4 (Luxury):** 586 restaurants ($6.14\%$)

### 5.2 Digital Services Availability
- **Online Delivery (`Has Online delivery`):**
  - No: 7,100 ($74.34\%$)
  - Yes: 2,451 ($25.66\%$)
- **Table Booking (`Has Table booking`):**
  - No: 8,393 ($87.88\%$)
  - Yes: 1,158 ($12.12\%$)

### 5.3 Rating Text Categories
- **Average:** 3,737 ($39.13\%$)
- **Not rated:** 2,148 ($22.49\%$)
- **Good:** 2,100 ($21.99\%$)
- **Very Good:** 1,079 ($11.30\%$)
- **Excellent:** 301 ($3.15\%$)
- **Poor:** 186 ($1.95\%$)

### 5.4 Top Operating Municipalities
1. **New Delhi:** 5,473 restaurants ($57.30\%$)
2. **Gurgaon:** 1,118 restaurants ($11.71\%$)
3. **Noida:** 1,080 restaurants ($11.31\%$)
4. **Faridabad:** 251 restaurants ($2.63\%$)
5. **Ghaziabad:** 25 restaurants ($0.26\%$)

---

## 6. Preprocessing & Data Cleaning Protocol

1. **Preservation of Raw Artifacts:** The original dataset file `Dataset .csv` is treated as strictly read-only and preserved untouched.
2. **Standardized Processed Dataset:** Cleaned, validated tabular data is persisted to `data/processed/cleaned_dataset.csv`.
3. **Feature Engineering:**
   - `Cuisine_List`: Tokenized individual cuisines list.
   - `Cuisine_Count`: Number of cuisines served per establishment.
   - `Is_Rated`: Binary indicator for `Aggregate rating > 0`.
   - `Review_Length`: Character count of qualitative rating descriptors.
   - `Review_Word_Count`: Word token count of qualitative rating descriptors.
