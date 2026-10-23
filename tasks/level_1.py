"""
Cognifyz Data Analysis Internship - Level 1 Analysis
Tasks:
  1. Top Cuisines
  2. City Analysis
  3. Price Range Distribution
  4. Online Delivery
"""

from collections import Counter
from pathlib import Path
import sys
import os

# Ensure project root is in sys.path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

from src.data_cleaner import clean_dataset
from src.visualization_utils import (
    apply_plot_style,
    save_chart,
    add_bar_labels,
    PRIMARY_COLOR,
    SECONDARY_COLOR,
    ACCENT_COLOR,
    SUCCESS_COLOR,
)


def run_task_1_top_cuisines(df: pd.DataFrame) -> pd.DataFrame:
    """
    Level 1 - Task 1: Top Cuisines
    - Determine the top three most common cuisines in the dataset.
    - Calculate the percentage of restaurants that serve each of the top cuisines.
    """
    print("\n--- Running Level 1, Task 1: Top Cuisines ---")
    total_restaurants = len(df)

    # 1. Individual cuisine occurrence (exploded)
    all_cuisines = [c for sublist in df["Cuisine_List"] for c in sublist]
    cuisine_counter = Counter(all_cuisines)
    top_cuisines_data = []

    for rank, (cuisine, count) in enumerate(cuisine_counter.most_common(10), 1):
        pct_total = (count / total_restaurants) * 100
        top_cuisines_data.append({
            "Rank": rank,
            "Cuisine": cuisine,
            "Restaurant_Count": count,
            "Percentage_of_Total": round(pct_total, 2),
        })

    df_top_cuisines = pd.DataFrame(top_cuisines_data)

    # Save table
    tables_dir = PROJECT_ROOT / "outputs" / "tables"
    tables_dir.mkdir(parents=True, exist_ok=True)
    table_path = tables_dir / "level1_task1_top_cuisines.csv"
    df_top_cuisines.to_csv(table_path, index=False)
    print(f"Saved table: {table_path}")

    # Top 3 summary
    top_3 = df_top_cuisines.head(3)
    print("Top 3 Cuisines:")
    for _, row in top_3.iterrows():
        print(f"  {row['Rank']}. {row['Cuisine']}: {row['Restaurant_Count']} restaurants ({row['Percentage_of_Total']}%)")

    # Generate Chart
    apply_plot_style()
    fig, ax = plt.subplots(figsize=(10, 6))
    plot_df = df_top_cuisines.head(10).sort_values(by="Restaurant_Count", ascending=True)

    colors = [PRIMARY_COLOR if r <= 3 else "#8da0cb" for r in plot_df["Rank"]]
    bars = ax.barh(plot_df["Cuisine"], plot_df["Restaurant_Count"], color=colors, edgecolor="none", height=0.65)

    # Annotate with count and percentage
    for bar, pct in zip(bars, plot_df["Percentage_of_Total"]):
        width = bar.get_width()
        ax.annotate(
            f" {width:,} ({pct:.1f}%)",
            xy=(width, bar.get_y() + bar.get_height() / 2),
            xytext=(4, 0),
            textcoords="offset points",
            va="center",
            ha="left",
            fontsize=9,
            fontweight="bold",
            color="#222222",
        )

    ax.set_title("Top 10 Most Common Cuisines (Top 3 Highlighted)", pad=15)
    ax.set_xlabel("Number of Restaurants")
    ax.set_ylabel("Cuisine")
    ax.set_xlim(0, max(plot_df["Restaurant_Count"]) * 1.18)
    sns.despine(left=False, bottom=False)

    chart_path = save_chart(fig, "level1_task1_top_cuisines.png")
    print(f"Saved chart: {chart_path}")

    return df_top_cuisines


def run_task_2_city_analysis(df: pd.DataFrame) -> pd.DataFrame:
    """
    Level 1 - Task 2: City Analysis
    - Identify the city with the highest number of restaurants in the dataset.
    - Calculate the average rating for restaurants in each city.
    - Determine the city with the highest average rating.
    """
    print("\n--- Running Level 1, Task 2: City Analysis ---")

    # Group by City
    city_stats = df.groupby("City").agg(
        Restaurant_Count=("Restaurant ID", "count"),
        Average_Rating_All=("Aggregate rating", "mean"),
        Average_Rating_Rated=("Aggregate rating", lambda x: x[x > 0].mean()),
        Median_Rating=("Aggregate rating", "median"),
        Std_Rating=("Aggregate rating", "std"),
        Total_Votes=("Votes", "sum"),
    ).reset_index()

    city_stats["Average_Rating_All"] = city_stats["Average_Rating_All"].round(2)
    city_stats["Average_Rating_Rated"] = city_stats["Average_Rating_Rated"].round(2)
    city_stats["Median_Rating"] = city_stats["Median_Rating"].round(2)

    # Sort and identify extremes
    by_count = city_stats.sort_values(by="Restaurant_Count", ascending=False).reset_index(drop=True)
    top_city_by_count = by_count.iloc[0]
    print(f"City with highest restaurant count: {top_city_by_count['City']} ({top_city_by_count['Restaurant_Count']} restaurants)")

    # Highest average rating: raw vs sample-size thresholded (min 10 restaurants)
    by_rating_raw = city_stats.sort_values(by="Average_Rating_All", ascending=False).reset_index(drop=True)
    highest_rated_raw = by_rating_raw.iloc[0]
    print(f"City with highest average rating (raw): {highest_rated_raw['City']} (Rating: {highest_rated_raw['Average_Rating_All']})")

    significant_cities = city_stats[city_stats["Restaurant_Count"] >= 10].sort_values(
        by="Average_Rating_All", ascending=False
    ).reset_index(drop=True)
    highest_rated_sig = significant_cities.iloc[0]
    print(f"City with highest average rating (min 10 restaurants): {highest_rated_sig['City']} (Rating: {highest_rated_sig['Average_Rating_All']})")

    # Save table
    tables_dir = PROJECT_ROOT / "outputs" / "tables"
    table_path = tables_dir / "level1_task2_city_analysis.csv"
    city_stats.sort_values(by="Restaurant_Count", ascending=False).to_csv(table_path, index=False)
    print(f"Saved table: {table_path}")

    # Visualizations
    apply_plot_style()

    # Chart 1: Top 10 cities by restaurant volume
    fig1, ax1 = plt.subplots(figsize=(10, 6))
    top_10_cities = by_count.head(10).sort_values(by="Restaurant_Count", ascending=True)
    bars1 = ax1.barh(top_10_cities["City"], top_10_cities["Restaurant_Count"], color=PRIMARY_COLOR, height=0.65)
    for bar in bars1:
        w = bar.get_width()
        ax1.annotate(f" {w:,}", (w, bar.get_y() + bar.get_height() / 2),
                     xytext=(4, 0), textcoords="offset points", va="center", ha="left",
                     fontsize=9, fontweight="bold", color="#333333")
    ax1.set_title("Top 10 Cities by Restaurant Count", pad=15)
    ax1.set_xlabel("Number of Restaurants")
    ax1.set_ylabel("City")
    ax1.set_xlim(0, max(top_10_cities["Restaurant_Count"]) * 1.15)
    sns.despine(left=False, bottom=False)
    save_chart(fig1, "level1_task2_top_cities_by_restaurants.png")

    # Chart 2: Top cities by average rating (cities with >= 10 restaurants for statistical significance)
    fig2, ax2 = plt.subplots(figsize=(10, 6))
    top_10_rated = significant_cities.head(10).sort_values(by="Average_Rating_All", ascending=True)
    bars2 = ax2.barh(top_10_rated["City"], top_10_rated["Average_Rating_All"], color=SUCCESS_COLOR, height=0.65)
    for bar in bars2:
        w = bar.get_width()
        ax2.annotate(f" {w:.2f}", (w, bar.get_y() + bar.get_height() / 2),
                     xytext=(4, 0), textcoords="offset points", va="center", ha="left",
                     fontsize=9, fontweight="bold", color="#333333")
    ax2.set_title("Top 10 Cities by Average Rating (Minimum 10 Restaurants)", pad=15)
    ax2.set_xlabel("Average Rating (0.0 - 5.0)")
    ax2.set_ylabel("City")
    ax2.set_xlim(0, 5.2)
    sns.despine(left=False, bottom=False)
    save_chart(fig2, "level1_task2_top_cities_by_rating.png")

    return city_stats


def run_task_3_price_range_distribution(df: pd.DataFrame) -> pd.DataFrame:
    """
    Level 1 - Task 3: Price Range Distribution
    - Create a histogram or bar chart to visualize the distribution of price ranges.
    - Calculate the percentage of restaurants in each price range category.
    """
    print("\n--- Running Level 1, Task 3: Price Range Distribution ---")
    total_restaurants = len(df)

    price_counts = df["Price range"].value_counts().sort_index()
    tier_labels = {1: "Tier 1 (Budget)", 2: "Tier 2 (Mid-Range)", 3: "Tier 3 (Upscale)", 4: "Tier 4 (Fine Dining)"}

    price_data = []
    cum_pct = 0.0
    for pr, count in price_counts.items():
        pct = (count / total_restaurants) * 100
        cum_pct += pct
        price_data.append({
            "Price_Range": pr,
            "Tier_Name": tier_labels.get(pr, f"Tier {pr}"),
            "Restaurant_Count": count,
            "Percentage": round(pct, 2),
            "Cumulative_Percentage": round(cum_pct, 2),
        })

    df_price = pd.DataFrame(price_data)

    # Save table
    tables_dir = PROJECT_ROOT / "outputs" / "tables"
    table_path = tables_dir / "level1_task3_price_range_distribution.csv"
    df_price.to_csv(table_path, index=False)
    print(f"Saved table: {table_path}")

    for _, row in df_price.iterrows():
        print(f"  {row['Tier_Name']}: {row['Restaurant_Count']} restaurants ({row['Percentage']}%)")

    # Generate Chart
    apply_plot_style()
    fig, ax = plt.subplots(figsize=(8, 6))
    colors = [PRIMARY_COLOR, SECONDARY_COLOR, ACCENT_COLOR, SUCCESS_COLOR]
    bars = ax.bar(
        [r["Tier_Name"] for _, r in df_price.iterrows()],
        df_price["Restaurant_Count"],
        color=colors,
        edgecolor="#333333",
        linewidth=0.8,
        width=0.6,
    )

    for bar, pct in zip(bars, df_price["Percentage"]):
        h = bar.get_height()
        ax.annotate(
            f"{h:,}\n({pct:.1f}%)",
            xy=(bar.get_x() + bar.get_width() / 2, h),
            xytext=(0, 5),
            textcoords="offset points",
            ha="center",
            va="bottom",
            fontsize=10,
            fontweight="bold",
            color="#222222",
        )

    ax.set_title("Distribution of Restaurants Across Price Ranges", pad=15)
    ax.set_xlabel("Price Range Tier")
    ax.set_ylabel("Number of Restaurants")
    ax.set_ylim(0, max(df_price["Restaurant_Count"]) * 1.18)
    sns.despine(left=False, bottom=False)

    chart_path = save_chart(fig, "level1_task3_price_range_distribution.png")
    print(f"Saved chart: {chart_path}")

    return df_price


def run_task_4_online_delivery(df: pd.DataFrame) -> pd.DataFrame:
    """
    Level 1 - Task 4: Online Delivery
    - Determine the percentage of restaurants that offer online delivery.
    - Compare the average ratings of restaurants with and without online delivery.
    """
    print("\n--- Running Level 1, Task 4: Online Delivery ---")
    total_restaurants = len(df)

    od_counts = df["Has Online delivery"].value_counts()
    online_yes = od_counts.get("Yes", 0)
    online_no = od_counts.get("No", 0)

    pct_yes = (online_yes / total_restaurants) * 100
    pct_no = (online_no / total_restaurants) * 100

    print(f"Offers Online Delivery: {online_yes} ({pct_yes:.2f}%)")
    print(f"Does NOT Offer Online Delivery: {online_no} ({pct_no:.2f}%)")

    # Rating comparisons (All vs Rated-only)
    avg_all_yes = df[df["Has Online delivery"] == "Yes"]["Aggregate rating"].mean()
    avg_all_no = df[df["Has Online delivery"] == "No"]["Aggregate rating"].mean()

    rated_df = df[df["Is_Rated"]]
    avg_rated_yes = rated_df[rated_df["Has Online delivery"] == "Yes"]["Aggregate rating"].mean()
    avg_rated_no = rated_df[rated_df["Has Online delivery"] == "No"]["Aggregate rating"].mean()

    # Statistical test: Welch's t-test on ratings
    t_stat_all, p_val_all = stats.ttest_ind(
        df[df["Has Online delivery"] == "Yes"]["Aggregate rating"],
        df[df["Has Online delivery"] == "No"]["Aggregate rating"],
        equal_var=False,
    )
    t_stat_rated, p_val_rated = stats.ttest_ind(
        rated_df[rated_df["Has Online delivery"] == "Yes"]["Aggregate rating"],
        rated_df[rated_df["Has Online delivery"] == "No"]["Aggregate rating"],
        equal_var=False,
    )

    comparison_data = [
        {
            "Online_Delivery": "Yes",
            "Restaurant_Count": online_yes,
            "Percentage": round(pct_yes, 2),
            "Average_Rating_All": round(avg_all_yes, 2),
            "Average_Rating_Rated_Only": round(avg_rated_yes, 2),
            "Median_Rating_All": round(df[df["Has Online delivery"] == "Yes"]["Aggregate rating"].median(), 2),
            "Median_Rating_Rated": round(rated_df[rated_df["Has Online delivery"] == "Yes"]["Aggregate rating"].median(), 2),
        },
        {
            "Online_Delivery": "No",
            "Restaurant_Count": online_no,
            "Percentage": round(pct_no, 2),
            "Average_Rating_All": round(avg_all_no, 2),
            "Average_Rating_Rated_Only": round(avg_rated_no, 2),
            "Median_Rating_All": round(df[df["Has Online delivery"] == "No"]["Aggregate rating"].median(), 2),
            "Median_Rating_Rated": round(rated_df[rated_df["Has Online delivery"] == "No"]["Aggregate rating"].median(), 2),
        },
    ]

    df_od = pd.DataFrame(comparison_data)

    # Save table
    tables_dir = PROJECT_ROOT / "outputs" / "tables"
    table_path = tables_dir / "level1_task4_online_delivery_comparison.csv"
    df_od.to_csv(table_path, index=False)
    print(f"Saved table: {table_path}")

    print(f"Average Rating (All): Yes = {avg_all_yes:.2f}, No = {avg_all_no:.2f} (Welch t={t_stat_all:.2f}, p={p_val_all:.2e})")
    print(f"Average Rating (Rated > 0): Yes = {avg_rated_yes:.2f}, No = {avg_rated_no:.2f} (Welch t={t_stat_rated:.2f}, p={p_val_rated:.2e})")

    # Visualizations
    apply_plot_style()

    # Chart 1: Donut chart of online delivery adoption
    fig1, ax1 = plt.subplots(figsize=(7, 7))
    wedges, texts, autotexts = ax1.pie(
        [online_yes, online_no],
        labels=["Online Delivery Available", "No Online Delivery"],
        autopct="%1.1f%%",
        startangle=140,
        colors=[SUCCESS_COLOR, SECONDARY_COLOR],
        wedgeprops=dict(width=0.45, edgecolor="white", linewidth=2),
        textprops=dict(fontsize=11, fontweight="semibold"),
    )
    for at in autotexts:
        at.set_fontsize(11)
        at.set_fontweight("bold")
    ax1.set_title(f"Proportion of Restaurants Offering Online Delivery\n(Total: {total_restaurants:,} Restaurants)", pad=15)
    save_chart(fig1, "level1_task4_online_delivery_percentage.png")

    # Chart 2: Grouped bar chart comparing ratings
    fig2, ax2 = plt.subplots(figsize=(8, 6))
    categories = ["All Restaurants\n(Including Unrated)", "Active Rated Restaurants\n(Aggregate Rating > 0)"]
    x = np.arange(len(categories))
    width = 0.35

    yes_vals = [avg_all_yes, avg_rated_yes]
    no_vals = [avg_all_no, avg_rated_no]

    rects1 = ax2.bar(x - width/2, yes_vals, width, label="With Online Delivery", color=SUCCESS_COLOR)
    rects2 = ax2.bar(x + width/2, no_vals, width, label="Without Online Delivery", color=SECONDARY_COLOR)

    for rects in [rects1, rects2]:
        for bar in rects:
            h = bar.get_height()
            ax2.annotate(f"{h:.2f}",
                         xy=(bar.get_x() + bar.get_width() / 2, h),
                         xytext=(0, 4), textcoords="offset points",
                         ha="center", va="bottom", fontsize=10, fontweight="bold")

    ax2.set_ylabel("Average Aggregate Rating")
    ax2.set_title("Average Rating Comparison: Online Delivery vs No Online Delivery", pad=15)
    ax2.set_xticks(x)
    ax2.set_xticklabels(categories)
    ax2.set_ylim(0, 4.5)
    ax2.legend(loc="upper right", frameon=True)
    sns.despine(left=False, bottom=False)
    save_chart(fig2, "level1_task4_rating_by_online_delivery.png")

    return df_od


def run_all_level_1():
    """Executes all Level 1 tasks."""
    print("=" * 60)
    print("EXECUTING LEVEL 1 ANALYSIS")
    print("=" * 60)
    df = clean_dataset()
    t1 = run_task_1_top_cuisines(df)
    t2 = run_task_2_city_analysis(df)
    t3 = run_task_3_price_range_distribution(df)
    t4 = run_task_4_online_delivery(df)
    print("\nLevel 1 Analysis Completed Successfully!\n")
    return {"top_cuisines": t1, "city_analysis": t2, "price_range": t3, "online_delivery": t4}


if __name__ == "__main__":
    run_all_level_1()
