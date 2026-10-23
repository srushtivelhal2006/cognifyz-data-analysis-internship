"""
Generator script to build interactive Jupyter Notebooks for Level 1, Level 2, and Level 3.
"""

import json
from pathlib import Path


def create_notebook(title: str, level_num: int, tasks_code: list, output_file: Path):
    cells = []

    # Title cell
    cells.append({
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            f"# Cognifyz Data Analysis Internship — Level {level_num} Analysis\n",
            f"**Intern:** Srushti Velhal | **Role:** Data Analysis Intern  \n",
            f"**Organization:** Cognifyz IT Solutions Pvt. Ltd.  \n",
            f"**Task Level:** Level {level_num}  \n",
            "---\n",
            f"This interactive notebook contains the complete data processing, statistical calculations, visualizations, and business interpretations for Level {level_num} of the Cognifyz Data Analysis Internship.\n",
        ],
    })

    # Setup cell
    cells.append({
        "cell_type": "code",
        "execution_count": 1,
        "metadata": {},
        "outputs": [],
        "source": [
            "# 1. Environment & Path Setup\n",
            "import sys\n",
            "from pathlib import Path\n",
            "PROJECT_ROOT = Path('.').resolve().parent if Path('.').resolve().name == 'notebooks' else Path('.').resolve()\n",
            "if str(PROJECT_ROOT) not in sys.path:\n",
            "    sys.path.insert(0, str(PROJECT_ROOT))\n",
            "\n",
            "# 2. Import Data Analysis Stack\n",
            "import pandas as pd\n",
            "import numpy as np\n",
            "import matplotlib.pyplot as plt\n",
            "import seaborn as sns\n",
            "\n",
            "# 3. Load & Clean Dataset\n",
            "from src.data_cleaner import clean_dataset\n",
            "from src.visualization_utils import apply_plot_style\n",
            "\n",
            "apply_plot_style()\n",
            "df = clean_dataset()\n",
            "print(f'Successfully loaded cleaned dataset: {df.shape[0]:,} rows, {df.shape[1]} columns.')\n",
        ],
    })

    # Tasks cells
    for task_name, task_md, task_code in tasks_code:
        cells.append({
            "cell_type": "markdown",
            "metadata": {},
            "source": [f"## {task_name}\n", task_md],
        })
        cells.append({
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [task_code],
        })

    nb = {
        "cells": cells,
        "metadata": {
            "language_info": {
                "name": "python",
                "version": "3.13.0",
            },
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3",
            },
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }

    output_file.parent.mkdir(parents=True, exist_ok=True)
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(nb, f, indent=2)
    print(f"Created notebook: {output_file}")


def generate_all_notebooks():
    root = Path(__file__).resolve().parent.parent
    nb_dir = root / "notebooks"
    nb_dir.mkdir(parents=True, exist_ok=True)

    # Level 1 Notebook
    l1_tasks = [
        (
            "Task 1: Top Cuisines",
            "### Objective:\n- Determine the top three most common cuisines in the dataset.\n- Calculate the percentage of restaurants that serve each of the top cuisines.\n",
            "from tasks.level_1 import run_task_1_top_cuisines\nres1 = run_task_1_top_cuisines(df)\nres1\n",
        ),
        (
            "Task 2: City Analysis",
            "### Objective:\n- Identify the city with the highest number of restaurants in the dataset.\n- Calculate the average rating for restaurants in each city.\n- Determine the city with the highest average rating.\n",
            "from tasks.level_1 import run_task_2_city_analysis\nres2 = run_task_2_city_analysis(df)\nres2.head(10)\n",
        ),
        (
            "Task 3: Price Range Distribution",
            "### Objective:\n- Create a histogram or bar chart to visualize the distribution of price ranges among the restaurants.\n- Calculate the percentage of restaurants in each price range category.\n",
            "from tasks.level_1 import run_task_3_price_range_distribution\nres3 = run_task_3_price_range_distribution(df)\nres3\n",
        ),
        (
            "Task 4: Online Delivery",
            "### Objective:\n- Determine the percentage of restaurants that offer online delivery.\n- Compare the average ratings of restaurants with and without online delivery.\n",
            "from tasks.level_1 import run_task_4_online_delivery\nres4 = run_task_4_online_delivery(df)\nres4\n",
        ),
    ]
    create_notebook("Level 1 Analysis", 1, l1_tasks, nb_dir / "level_1_analysis.ipynb")

    # Level 2 Notebook
    l2_tasks = [
        (
            "Task 1: Restaurant Ratings",
            "### Objective:\n- Analyze the distribution of aggregate ratings and determine the most common rating range.\n- Calculate the average number of votes received by restaurants.\n",
            "from tasks.level_2 import run_task_1_restaurant_ratings\nres1 = run_task_1_restaurant_ratings(df)\nres1\n",
        ),
        (
            "Task 2: Cuisine Combination",
            "### Objective:\n- Identify the most common combinations of cuisines in the dataset.\n- Determine if certain cuisine combinations tend to have higher ratings.\n",
            "from tasks.level_2 import run_task_2_cuisine_combinations\nres2 = run_task_2_cuisine_combinations(df)\nres2.head(10)\n",
        ),
        (
            "Task 3: Geographic Analysis",
            "### Objective:\n- Plot the locations of restaurants on a map using longitude and latitude coordinates.\n- Identify any patterns or clusters of restaurants in specific areas.\n",
            "from tasks.level_2 import run_task_3_geographic_analysis\nres3 = run_task_3_geographic_analysis(df)\nres3.head(10)\n",
        ),
        (
            "Task 4: Restaurant Chains",
            "### Objective:\n- Identify if there are any restaurant chains present in the dataset.\n- Analyze the ratings and popularity of different restaurant chains.\n",
            "from tasks.level_2 import run_task_4_restaurant_chains\nres4 = run_task_4_restaurant_chains(df)\nres4.head(10)\n",
        ),
    ]
    create_notebook("Level 2 Analysis", 2, l2_tasks, nb_dir / "level_2_analysis.ipynb")

    # Level 3 Notebook
    l3_tasks = [
        (
            "Task 1: Restaurant Reviews",
            "### Objective:\n- Analyze the text reviews to identify the most common positive and negative keywords.\n- Calculate the average length of reviews and explore if there is a relationship between review length and rating.\n",
            "from tasks.level_3 import run_task_1_restaurant_reviews\nres1 = run_task_1_restaurant_reviews(df)\nres1\n",
        ),
        (
            "Task 2: Votes Analysis",
            "### Objective:\n- Identify the restaurants with the highest and lowest number of votes.\n- Analyze if there is a correlation between the number of votes and the rating of a restaurant.\n",
            "from tasks.level_3 import run_task_2_votes_analysis\nres2 = run_task_2_votes_analysis(df)\nres2\n",
        ),
        (
            "Task 3: Price Range vs Online Delivery and Table Booking",
            "### Objective:\n- Analyze if there is a relationship between the price range and the availability of online delivery and table booking.\n- Determine if higher-priced restaurants are more likely to offer these services.\n",
            "from tasks.level_3 import run_task_3_price_vs_services\nres3 = run_task_3_price_vs_services(df)\nres3\n",
        ),
    ]
    create_notebook("Level 3 Analysis", 3, l3_tasks, nb_dir / "level_3_analysis.ipynb")


if __name__ == "__main__":
    generate_all_notebooks()
