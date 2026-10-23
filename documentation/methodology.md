# Technical Methodology & Analytical Framework

**Intern Name:** Srushti Velhal  
**Role:** Data Analysis Intern  
**Organization:** Cognifyz IT Solutions Pvt. Ltd.  
**Project:** End-to-End Restaurant Data Intelligence  

---

## 1. Overview & Data Pipeline Architecture

The analytical pipeline follows a modular, deterministic, and test-driven architecture designed to process, analyze, and visualize restaurant industry metrics from raw ingestion to publication-ready reports.

```
+-------------------------------------------------------------------------+
|                         RAW DATA INGESTION                              |
|           Dataset .csv (9,551 records, 21 columns, UTF-8)                |
+-------------------------------------------------------------------------+
                                    |
                                    v
+-------------------------------------------------------------------------+
|                  CLEANING & FEATURE ENGINEERING                         |
|  - Whitespace trimming across textual attributes                        |
|  - Imputation of missing Cuisines (9 nulls -> 'Unknown')                |
|  - Tokenization: Cuisine_List, Cuisine_Count                            |
|  - Binary classification: Is_Rated (Aggregate rating > 0.0)             |
|  - NLP features: Review_Length, Review_Word_Count                       |
|  - Stratification: Rating_Range bins [0.0-1.9, ..., 4.5-5.0]             |
+-------------------------------------------------------------------------+
                                    |
         +--------------------------+--------------------------+
         |                          |                          |
         v                          v                          v
+------------------+      +-------------------+      +--------------------+
|     LEVEL 1      |      |      LEVEL 2      |      |      LEVEL 3       |
| - Top Cuisines   |      | - Rating Ranges   |      | - Text Mining      |
| - City Analysis  |      | - Cuisine Combos  |      | - Votes & Rank     |
| - Price Tiers    |      | - Geospatial Maps |      | - Price vs Service |
| - Delivery Impact|      | - Brand Chains    |      | - Chi-Square Tests |
+------------------+      +-------------------+      +--------------------+
         |                          |                          |
         +--------------------------+--------------------------+
                                    |
                                    v
+-------------------------------------------------------------------------+
|                     QUALITY ASSURANCE & TESTING                         |
|  - 19 Automated unit and integration tests (unittest suite)             |
|  - 100% Pass Rate: schema integrity, bounds checks, mathematical proofs|
+-------------------------------------------------------------------------+
```

---

## 2. Preprocessing & Data Sanitization Decisions

### 2.1 The Zero-Rating Anomaly & Dual-Cohort Protocol
A critical exploratory insight was discovering that **2,148 restaurants** ($22.49\%$ of the dataset) have an `Aggregate rating` of `0.0`, categorized with `Rating text == 'Not rated'`. If treated naively as a standard numerical 0, these records introduce massive downward distortion into means, standard deviations, and correlation coefficients.

To preserve scientific rigor, all tasks involving ratings implement a **Dual-Cohort Analytical Protocol**:
1. **Total Cohort ($N = 9,551$):** Reflects absolute platform population parameters.
2. **Active Rated Cohort ($N = 7,403$, `Aggregate rating > 0.0`):** Reflects authentic consumer sentiment among engaged customers.

### 2.2 Missing Cuisine Imputation
The `Cuisines` feature possessed 9 missing values ($0.094\%$). Dropping these records would delete valid geographical and financial data. Consequently:
- For general profiling, missing entries were imputed with string `'Unknown'`.
- For cuisine-specific parsing (`Cuisine_List`), missing entries were excluded from cuisine count aggregations to prevent synthetic cuisine inflation.

### 2.3 Coordinate Validation
Of the 9,551 records, 499 entries had $(0.0, 0.0)$ latitude and longitude coordinates (unmapped entries). These were strictly filtered out during geospatial plotting (`level2_task3`) to prevent severe skewing of continental bounding boxes.

---

## 3. Mathematical Formulations & Statistical Tests

### 3.1 Market Penetration & Percentage Calculation
For any categorical subset $S$ within population $P$:
$$\text{Percentage}(S) = \left( \frac{\sum_{i \in P} \mathbb{I}(x_i \in S)}{N} \right) \times 100\%$$

### 3.2 Cuisine Combination Normalization
Raw cuisine strings often contain identical cuisines in varying permutations (e.g., `"North Indian, Chinese"` vs `"Chinese, North Indian"`). To ensure true combination frequencies:
$$\text{Normalized Combination} = \text{join}\left(\text{sort}\left(\text{tokenize}(C)\right), \text{", "}\right)$$

### 3.3 Welch's Two-Sample t-Test
When comparing aggregate ratings between cohorts with unequal sample sizes and variances (e.g., Online Delivery Yes [$N_1=2,451$] vs No [$N_2=7,100$]):
$$t = \frac{\bar{X}_1 - \bar{X}_2}{\sqrt{\frac{s_1^2}{N_1} + \frac{s_2^2}{N_2}}}$$
Degrees of freedom calculated via the Welch–Satterthwaite equation:
$$\nu \approx \frac{\left(\frac{s_1^2}{N_1} + \frac{s_2^2}{N_2}\right)^2}{\frac{(s_1^2 / N_1)^2}{N_1 - 1} + \frac{(s_2^2 / N_2)^2}{N_2 - 1}}$$

### 3.4 Bivariate Correlation Analysis

#### Pearson Product-Moment Correlation ($r$)
Evaluates linear dependency between continuous variables (e.g., Votes vs Rating):
$$r = \frac{\sum_{i=1}^n (x_i - \bar{x})(y_i - \bar{y})}{\sqrt{\sum_{i=1}^n (x_i - \bar{x})^2} \sqrt{\sum_{i=1}^n (y_i - \bar{y})^2}}$$

#### Spearman Rank-Order Correlation ($\rho$)
Evaluates monotonic relationships regardless of distribution normality or logarithmic skewness:
$$\rho = 1 - \frac{6 \sum d_i^2}{n(n^2 - 1)}$$
where $d_i = \text{rank}(x_i) - \text{rank}(y_i)$.

### 3.5 Categorical Association: Pearson's Chi-Square Test & Cramér's V
To evaluate whether service availability (`Has Online delivery`, `Has Table booking`) depends on ordinal price tiers (`Price range`):

$$\chi^2 = \sum_{i=1}^r \sum_{j=1}^c \frac{(O_{ij} - E_{ij})^2}{E_{ij}}$$
where $E_{ij} = \frac{R_i \times C_j}{N}$.

#### Cramér's V (Effect Size)
Quantifies strength of association for tables larger than $2 \times 2$:
$$V = \sqrt{\frac{\chi^2}{n \cdot \min(r - 1, c - 1)}}$$

---

## 4. Visualization & Aesthetic Standards

Visual assets are generated programmatically following strict publication standards:
- **Style:** Clean Seaborn `whitegrid` theme with custom color palette (`#2b5c8f` primary, `#e07a5f` secondary, `#81b29a` success).
- **Resolution:** 300 Dots Per Inch (DPI) vector-rasterized PNGs with tight bounding box (`bbox_inches='tight'`).
- **Typography:** Professional sans-serif font family hierarchy (Titles: 14pt bold, Axis Labels: 12pt semibold, Ticks: 10pt regular).
- **Data Ink Ratio:** Direct data labels annotated on bar ends and scatter points to avoid cognitive load and ambiguous axis interpolation.
