"""
Cognifyz Data Analysis Internship - Level 2 Analysis
Tasks:
  1. Restaurant Ratings
  2. Cuisine Combination
  3. Geographic Analysis
  4. Restaurant Chains
"""

from collections import Counter
from pathlib import Path
import sys
import os

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from src.data_cleaner import clean_dataset
from src.visualization_utils import (
    apply_plot_style,
    save_chart,
    PRIMARY_COLOR,
    SECONDARY_COLOR,
    ACCENT_COLOR,
    SUCCESS_COLOR,
)


def run_task_1_restaurant_ratings(df: pd.DataFrame) -> pd.DataFrame:
    """
    Level 2 - Task 1: Restaurant Ratings
    - Analyze the distribution of aggregate ratings and determine the most common rating range.
    - Calculate the average number of votes received by restaurants.
    """
    print("\n--- Running Level 2, Task 1: Restaurant Ratings ---")
    total_restaurants = len(df)

    # 1. Discrete rating ranges distribution
    range_counts = df["Rating_Range"].value_counts().sort_index()
    range_data = []
    for r_label, count in range_counts.items():
        pct = (count / total_restaurants) * 100
        range_data.append({
            "Rating_Range": str(r_label),
            "Restaurant_Count": count,
            "Percentage": round(pct, 2),
        })

    df_ranges = pd.DataFrame(range_data)
    most_common_range = df_ranges.sort_values(by="Restaurant_Count", ascending=False).iloc[0]
    print(f"Most common rating range: {most_common_range['Rating_Range']} with {most_common_range['Restaurant_Count']} restaurants ({most_common_range['Percentage']}%)")

    # If considering only rated restaurants (> 0.0)
    rated_df = df[df["Is_Rated"]]
    rated_range_counts = rated_df["Rating_Range"].value_counts().sort_index()
    most_common_rated_range = rated_range_counts.sort_values(ascending=False).index[0]
    print(f"Most common range among rated (>0.0): {most_common_rated_range} ({rated_range_counts[most_common_rated_range]} restaurants)")

    # 2. Average votes calculation
    mean_votes = df["Votes"].mean()
    median_votes = df["Votes"].median()
    max_votes = df["Votes"].max()
    min_votes = df["Votes"].min()
    print(f"Votes Statistics: Mean = {mean_votes:.2f}, Median = {median_votes:.1f}, Min = {min_votes}, Max = {max_votes}")

    # Save table
    tables_dir = PROJECT_ROOT / "outputs" / "tables"
    table_path = tables_dir / "level2_task1_rating_distribution.csv"
    df_ranges.to_csv(table_path, index=False)
    print(f"Saved table: {table_path}")

    # Visualizations
    apply_plot_style()

    # Chart 1: Continuous Histogram & KDE
    fig1, ax1 = plt.subplots(figsize=(10, 6))
    sns.histplot(df["Aggregate rating"], bins=25, kde=True, color=PRIMARY_COLOR, ax=ax1, edgecolor="white", linewidth=1.2)
    ax1.axvline(df["Aggregate rating"].mean(), color=SECONDARY_COLOR, linestyle="--", linewidth=2, label=f"Mean: {df['Aggregate rating'].mean():.2f}")
    ax1.axvline(df["Aggregate rating"].median(), color=SUCCESS_COLOR, linestyle=":", linewidth=2, label=f"Median: {df['Aggregate rating'].median():.2f}")
    ax1.set_title("Distribution of Aggregate Ratings (with KDE)", pad=15)
    ax1.set_xlabel("Aggregate Rating (0.0 - 5.0)")
    ax1.set_ylabel("Number of Restaurants")
    ax1.legend(frameon=True)
    sns.despine(left=False, bottom=False)
    save_chart(fig1, "level2_task1_rating_histogram.png")

    # Chart 2: Categorical Rating Ranges Bar Chart
    fig2, ax2 = plt.subplots(figsize=(10, 6))
    bars = ax2.bar(df_ranges["Rating_Range"], df_ranges["Restaurant_Count"], color=PRIMARY_COLOR, edgecolor="#333333", width=0.6)
    for bar, pct in zip(bars, df_ranges["Percentage"]):
        h = bar.get_height()
        ax2.annotate(
            f"{h:,}\n({pct:.1f}%)",
            xy=(bar.get_x() + bar.get_width() / 2, h),
            xytext=(0, 4),
            textcoords="offset points",
            ha="center",
            va="bottom",
            fontsize=9,
            fontweight="bold",
        )
    ax2.set_title(f"Restaurant Count by Rating Range (Most Common: {most_common_range['Rating_Range']})", pad=15)
    ax2.set_xlabel("Aggregate Rating Range")
    ax2.set_ylabel("Number of Restaurants")
    ax2.set_ylim(0, max(df_ranges["Restaurant_Count"]) * 1.2)
    sns.despine(left=False, bottom=False)
    save_chart(fig2, "level2_task1_rating_ranges.png")

    return df_ranges


def run_task_2_cuisine_combinations(df: pd.DataFrame) -> pd.DataFrame:
    """
    Level 2 - Task 2: Cuisine Combination
    - Identify the most common combinations of cuisines in the dataset.
    - Determine if certain cuisine combinations tend to have higher ratings.
    """
    print("\n--- Running Level 2, Task 2: Cuisine Combinations ---")

    # Multi-cuisine restaurants
    multi_df = df[df["Cuisine_Count"] >= 2].copy()
    multi_df["Sorted_Combination"] = multi_df["Cuisine_List"].apply(lambda x: ", ".join(sorted(x)))

    combo_stats = multi_df.groupby("Sorted_Combination").agg(
        Combination_Count=("Restaurant ID", "count"),
        Average_Rating_All=("Aggregate rating", "mean"),
        Average_Rating_Rated=("Aggregate rating", lambda x: x[x > 0].mean()),
        Average_Votes=("Votes", "mean"),
        Median_Rating=("Aggregate rating", "median"),
    ).reset_index()

    combo_stats["Average_Rating_All"] = combo_stats["Average_Rating_All"].round(2)
    combo_stats["Average_Rating_Rated"] = combo_stats["Average_Rating_Rated"].round(2)
    combo_stats["Average_Votes"] = combo_stats["Average_Votes"].round(1)

    # Top 10 most frequent combinations
    top_combos = combo_stats.sort_values(by="Combination_Count", ascending=False).head(10).reset_index(drop=True)
    print("Top 5 Most Common Cuisine Combinations:")
    for i, row in top_combos.head(5).iterrows():
        print(f"  {i+1}. {row['Sorted_Combination']}: {row['Combination_Count']} restaurants (Avg Rating: {row['Average_Rating_All']})")

    # Highly rated combinations with statistical significance (count >= 10)
    sig_combos = combo_stats[combo_stats["Combination_Count"] >= 10].sort_values(
        by="Average_Rating_All", ascending=False
    ).reset_index(drop=True)
    print("\nHighest Rated Frequent Combinations (Min 10 Restaurants):")
    for i, row in sig_combos.head(5).iterrows():
        print(f"  {i+1}. {row['Sorted_Combination']}: Avg Rating = {row['Average_Rating_All']} (Count = {row['Combination_Count']})")

    # Save table
    tables_dir = PROJECT_ROOT / "outputs" / "tables"
    table_path = tables_dir / "level2_task2_top_cuisine_combinations.csv"
    combo_stats.sort_values(by="Combination_Count", ascending=False).to_csv(table_path, index=False)
    print(f"Saved table: {table_path}")

    # Visualizations
    apply_plot_style()

    # Chart 1: Most Common Combinations
    fig1, ax1 = plt.subplots(figsize=(11, 6))
    plot_combos = top_combos.sort_values(by="Combination_Count", ascending=True)
    bars1 = ax1.barh(plot_combos["Sorted_Combination"], plot_combos["Combination_Count"], color=PRIMARY_COLOR, height=0.65)
    for bar in bars1:
        w = bar.get_width()
        ax1.annotate(f" {w:,}", (w, bar.get_y() + bar.get_height() / 2),
                     xytext=(4, 0), textcoords="offset points", va="center", ha="left",
                     fontsize=9, fontweight="bold")
    ax1.set_title("Top 10 Most Common Multi-Cuisine Combinations", pad=15)
    ax1.set_xlabel("Number of Restaurants")
    ax1.set_ylabel("Cuisine Combination")
    ax1.set_xlim(0, max(plot_combos["Combination_Count"]) * 1.15)
    sns.despine(left=False, bottom=False)
    save_chart(fig1, "level2_task2_common_cuisine_combinations.png")

    # Chart 2: Ratings of Top Frequent Combinations
    fig2, ax2 = plt.subplots(figsize=(11, 6))
    plot_rated_combos = sig_combos.head(10).sort_values(by="Average_Rating_All", ascending=True)
    bars2 = ax2.barh(plot_rated_combos["Sorted_Combination"], plot_rated_combos["Average_Rating_All"], color=SUCCESS_COLOR, height=0.65)
    for bar in bars2:
        w = bar.get_width()
        ax2.annotate(f" {w:.2f}", (w, bar.get_y() + bar.get_height() / 2),
                     xytext=(4, 0), textcoords="offset points", va="center", ha="left",
                     fontsize=9, fontweight="bold")
    ax2.set_title("Top 10 Highest Rated Cuisine Combinations (Minimum 10 Restaurants)", pad=15)
    ax2.set_xlabel("Average Rating (0.0 - 5.0)")
    ax2.set_ylabel("Cuisine Combination")
    ax2.set_xlim(0, 5.0)
    sns.despine(left=False, bottom=False)
    save_chart(fig2, "level2_task2_combination_ratings.png")

    return combo_stats


def run_task_3_geographic_analysis(df: pd.DataFrame) -> pd.DataFrame:
    """
    Level 2 - Task 3: Geographic Analysis
    - Plot the locations of restaurants on a map using longitude and latitude coordinates.
    - Identify any patterns or clusters of restaurants in specific areas.
    """
    print("\n--- Running Level 2, Task 3: Geographic Analysis ---")

    # Filter out invalid coordinates (0.0, 0.0)
    valid_geo = df[(df["Longitude"] != 0.0) & (df["Latitude"] != 0.0)].copy()
    print(f"Total valid coordinate entries: {len(valid_geo)} (Filtered {(len(df) - len(valid_geo))} unmapped coordinates)")

    # Identify major regional clusters
    city_clusters = valid_geo.groupby("City").agg(
        Restaurant_Count=("Restaurant ID", "count"),
        Mean_Latitude=("Latitude", "mean"),
        Mean_Longitude=("Longitude", "mean"),
        Min_Latitude=("Latitude", "min"),
        Max_Latitude=("Latitude", "max"),
        Min_Longitude=("Longitude", "min"),
        Max_Longitude=("Longitude", "max"),
        Average_Rating=("Aggregate rating", "mean"),
    ).reset_index().sort_values(by="Restaurant_Count", ascending=False)

    city_clusters["Mean_Latitude"] = city_clusters["Mean_Latitude"].round(4)
    city_clusters["Mean_Longitude"] = city_clusters["Mean_Longitude"].round(4)
    city_clusters["Average_Rating"] = city_clusters["Average_Rating"].round(2)

    # Save cluster summary table
    tables_dir = PROJECT_ROOT / "outputs" / "tables"
    table_path = tables_dir / "level2_task3_geographic_clusters.csv"
    city_clusters.to_csv(table_path, index=False)
    print(f"Saved table: {table_path}")

    # Visualizations
    apply_plot_style()

    # Chart 1: Global Geographic Distribution
    fig1, ax1 = plt.subplots(figsize=(12, 7))
    scatter = ax1.scatter(
        valid_geo["Longitude"],
        valid_geo["Latitude"],
        c=valid_geo["Aggregate rating"],
        cmap="viridis",
        alpha=0.6,
        s=18,
        edgecolors="none",
    )
    cbar = fig1.colorbar(scatter, ax=ax1, shrink=0.7)
    cbar.set_label("Aggregate Rating", fontsize=11, fontweight="bold")
    ax1.set_title("Global Spatial Distribution of Restaurants", pad=15)
    ax1.set_xlabel("Longitude (Decimal Degrees)")
    ax1.set_ylabel("Latitude (Decimal Degrees)")
    ax1.set_xlim(-180, 180)
    ax1.set_ylim(-60, 85)
    sns.despine(left=False, bottom=False)
    save_chart(fig1, "level2_task3_global_restaurant_distribution.png")

    # Chart 2: Focused Regional Cluster: Delhi NCR (Dominant epicenter with ~80% of data)
    delhi_ncr = valid_geo[valid_geo["City"].isin(["New Delhi", "Gurgaon", "Noida", "Faridabad"])]
    fig2, ax2 = plt.subplots(figsize=(10, 8))
    sns.scatterplot(
        data=delhi_ncr,
        x="Longitude",
        y="Latitude",
        hue="City",
        palette=[PRIMARY_COLOR, SECONDARY_COLOR, SUCCESS_COLOR, ACCENT_COLOR],
        alpha=0.7,
        s=25,
        ax=ax2,
    )
    ax2.set_title("Primary Regional Restaurant Cluster: Delhi NCR Epicenter", pad=15)
    ax2.set_xlabel("Longitude")
    ax2.set_ylabel("Latitude")
    ax2.set_xlim(76.8, 77.6)
    ax2.set_ylim(28.3, 28.9)
    ax2.legend(title="Municipality", frameon=True)
    sns.despine(left=False, bottom=False)
    save_chart(fig2, "level2_task3_delhi_ncr_density_cluster.png")

    return city_clusters


def run_task_4_restaurant_chains(df: pd.DataFrame) -> pd.DataFrame:
    """
    Level 2 - Task 4: Restaurant Chains
    - Identify if there are any restaurant chains present in the dataset.
    - Analyze the ratings and popularity of different restaurant chains.
    """
    print("\n--- Running Level 2, Task 4: Restaurant Chains ---")

    # Chain definition: establishments with multiple outlets (count >= 2)
    name_counts = df["Restaurant Name"].value_counts()
    chain_names = name_counts[name_counts >= 2].index
    print(f"Identified {len(chain_names):,} distinct restaurant chains with 2 or more locations.")

    chains_df = df[df["Restaurant Name"].isin(chain_names)]
    single_df = df[~df["Restaurant Name"].isin(chain_names)]

    chain_stats = chains_df.groupby("Restaurant Name").agg(
        Outlet_Count=("Restaurant ID", "count"),
        Average_Rating_All=("Aggregate rating", "mean"),
        Average_Rating_Rated=("Aggregate rating", lambda x: x[x > 0].mean()),
        Median_Rating=("Aggregate rating", "median"),
        Total_Votes=("Votes", "sum"),
        Average_Votes_Per_Outlet=("Votes", "mean"),
        Cities_Present=("City", "nunique"),
    ).reset_index()

    chain_stats["Average_Rating_All"] = chain_stats["Average_Rating_All"].round(2)
    chain_stats["Average_Rating_Rated"] = chain_stats["Average_Rating_Rated"].round(2)
    chain_stats["Average_Votes_Per_Outlet"] = chain_stats["Average_Votes_Per_Outlet"].round(1)

    top_by_outlets = chain_stats.sort_values(by="Outlet_Count", ascending=False).reset_index(drop=True)
    top_by_votes = chain_stats.sort_values(by="Total_Votes", ascending=False).reset_index(drop=True)

    print("\nTop 5 Chains by Outlet Footprint:")
    for i, r in top_by_outlets.head(5).iterrows():
        print(f"  {i+1}. {r['Restaurant Name']}: {r['Outlet_Count']} outlets (Avg Rating: {r['Average_Rating_All']}, Total Votes: {r['Total_Votes']:,})")

    print("\nTop 5 Chains by Total Popularity (Votes):")
    for i, r in top_by_votes.head(5).iterrows():
        print(f"  {i+1}. {r['Restaurant Name']}: {r['Total_Votes']:,} votes ({r['Outlet_Count']} outlets, Avg Rating: {r['Average_Rating_All']})")

    # Overall Chain vs Independent comparison
    print(f"\nChains vs Independents Rating Comparison:")
    print(f"  Chains ({len(chains_df)} outlets): Mean Rating = {chains_df['Aggregate rating'].mean():.2f}, Mean Votes = {chains_df['Votes'].mean():.1f}")
    print(f"  Independents ({len(single_df)} outlets): Mean Rating = {single_df['Aggregate rating'].mean():.2f}, Mean Votes = {single_df['Votes'].mean():.1f}")

    # Save table
    tables_dir = PROJECT_ROOT / "outputs" / "tables"
    table_path = tables_dir / "level2_task4_restaurant_chains.csv"
    chain_stats.sort_values(by="Outlet_Count", ascending=False).to_csv(table_path, index=False)
    print(f"Saved table: {table_path}")

    # Visualizations
    apply_plot_style()

    # Chart 1: Top 10 Chains by Outlets
    fig1, ax1 = plt.subplots(figsize=(10, 6))
    plot_chains = top_by_outlets.head(10).sort_values(by="Outlet_Count", ascending=True)
    bars1 = ax1.barh(plot_chains["Restaurant Name"], plot_chains["Outlet_Count"], color=PRIMARY_COLOR, height=0.65)
    for bar in bars1:
        w = bar.get_width()
        ax1.annotate(f" {w:,} outlets", (w, bar.get_y() + bar.get_height() / 2),
                     xytext=(4, 0), textcoords="offset points", va="center", ha="left",
                     fontsize=9, fontweight="bold")
    ax1.set_title("Top 10 Restaurant Chains by Number of Outlets", pad=15)
    ax1.set_xlabel("Number of Outlets")
    ax1.set_ylabel("Restaurant Chain")
    ax1.set_xlim(0, max(plot_chains["Outlet_Count"]) * 1.2)
    sns.despine(left=False, bottom=False)
    save_chart(fig1, "level2_task4_top_chains_by_outlets.png")

    # Chart 2: Chain Ratings vs Popularity Bubble Plot (Top 25 chains)
    fig2, ax2 = plt.subplots(figsize=(11, 7))
    top_25_chains = top_by_outlets.head(25)
    scatter = ax2.scatter(
        top_25_chains["Total_Votes"],
        top_25_chains["Average_Rating_All"],
        s=top_25_chains["Outlet_Count"] * 15,
        alpha=0.7,
        color=SECONDARY_COLOR,
        edgecolors="#222222",
        linewidth=1.2,
    )

    # Annotate notable chains
    for _, row in top_25_chains.head(8).iterrows():
        ax2.annotate(
            row["Restaurant Name"],
            (row["Total_Votes"], row["Average_Rating_All"]),
            xytext=(6, 6),
            textcoords="offset points",
            fontsize=9,
            fontweight="bold",
        )

    ax2.set_title("Chain Popularity (Total Votes) vs Average Rating\n(Bubble size represents number of outlets)", pad=15)
    ax2.set_xlabel("Total Votes (Consumer Engagement)")
    ax2.set_ylabel("Average Aggregate Rating")
    ax2.set_ylim(1.5, 4.8)
    sns.despine(left=False, bottom=False)
    save_chart(fig2, "level2_task4_chain_ratings_vs_votes.png")

    return chain_stats


def run_all_level_2():
    """Executes all Level 2 tasks."""
    print("=" * 60)
    print("EXECUTING LEVEL 2 ANALYSIS")
    print("=" * 60)
    df = clean_dataset()
    t1 = run_task_1_restaurant_ratings(df)
    t2 = run_task_2_cuisine_combinations(df)
    t3 = run_task_3_geographic_analysis(df)
    t4 = run_task_4_restaurant_chains(df)
    print("\nLevel 2 Analysis Completed Successfully!\n")
    return {"ratings": t1, "cuisines": t2, "geo": t3, "chains": t4}


if __name__ == "__main__":
    run_all_level_2()
