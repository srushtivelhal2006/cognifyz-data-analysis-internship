"""
Visualization Utilities Module
Configures consistent styling, palettes, fonts, and high-resolution export.
"""

from pathlib import Path
from typing import Optional, Tuple
import matplotlib.pyplot as plt
import seaborn as sns

from src.data_loader import get_project_root

# Color Palettes & Global Settings
PRIMARY_COLOR = "#2b5c8f"
SECONDARY_COLOR = "#e07a5f"
ACCENT_COLOR = "#3d405b"
SUCCESS_COLOR = "#81b29a"
PALETTE_NAME = "deep"
DPI = 300


def apply_plot_style():
    """
    Applies consistent seaborn/matplotlib style settings across all charts.
    """
    sns.set_theme(style="whitegrid", palette=PALETTE_NAME)
    plt.rcParams["font.sans-serif"] = ["Segoe UI", "DejaVu Sans", "Helvetica", "Arial"]
    plt.rcParams["font.family"] = "sans-serif"
    plt.rcParams["axes.titlesize"] = 14
    plt.rcParams["axes.titleweight"] = "bold"
    plt.rcParams["axes.labelsize"] = 12
    plt.rcParams["axes.labelweight"] = "semibold"
    plt.rcParams["xtick.labelsize"] = 10
    plt.rcParams["ytick.labelsize"] = 10
    plt.rcParams["legend.fontsize"] = 10
    plt.rcParams["figure.titlesize"] = 16


def save_chart(
    fig: plt.Figure,
    filename: str,
    output_dir: Optional[Path] = None,
    dpi: int = DPI,
) -> Path:
    """
    Saves a figure to the outputs/charts directory with tight bounding box and high resolution.
    """
    if output_dir is None:
        root = get_project_root()
        output_dir = root / "outputs" / "charts"

    output_dir.mkdir(parents=True, exist_ok=True)
    target_path = output_dir / filename

    fig.tight_layout()
    fig.savefig(target_path, dpi=dpi, bbox_inches="tight")
    plt.close(fig)
    return target_path


def add_bar_labels(
    ax: plt.Axes,
    fmt: str = "{:.1f}",
    padding: float = 3.0,
    is_horizontal: bool = False,
):
    """
    Adds numeric data labels on top or next to bars in a bar plot.
    """
    for p in ax.patches:
        val = p.get_width() if is_horizontal else p.get_height()
        if val is None or val == 0:
            continue
        text = fmt.format(val)
        if is_horizontal:
            ax.annotate(
                text,
                (val, p.get_y() + p.get_height() / 2.0),
                xytext=(padding, 0),
                textcoords="offset points",
                ha="left",
                va="center",
                fontsize=9,
                fontweight="bold",
                color="#333333",
            )
        else:
            ax.annotate(
                text,
                (p.get_x() + p.get_width() / 2.0, val),
                xytext=(0, padding),
                textcoords="offset points",
                ha="center",
                va="bottom",
                fontsize=9,
                fontweight="bold",
                color="#333333",
            )
