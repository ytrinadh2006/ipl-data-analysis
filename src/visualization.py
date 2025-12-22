from pathlib import Path
from typing import Optional, Dict
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
OUTPUT_GRAPHS = PROJECT_ROOT / "output" / "graphs"

TEAM_COLORS: Dict[str, str] = {
    "Chennai Super Kings": "#F9CD05",
    "Mumbai Indians": "#004BA0",
    "Kolkata Knight Riders": "#3A225D",
    "Royal Challengers Bengaluru": "#EC1C24",
    "Rajasthan Royals": "#EA1A85",
    "Sunrisers Hyderabad": "#F26522",
    "Delhi Capitals": "#0078BC",
    "Punjab Kings": "#DD1F2D",
    "Gujarat Titans": "#1B2133",
    "Lucknow Super Giants": "#0057E7"
}

def setup_style():
    """Configure plot styling defaults."""
    sns.set_theme(style="whitegrid", palette="muted")
    plt.rcParams.update({
        'font.size': 11,
        'axes.labelsize': 12,
        'axes.titlesize': 14,
        'xtick.labelsize': 10,
        'ytick.labelsize': 10,
        'figure.titlesize': 16
    })
    OUTPUT_GRAPHS.mkdir(parents=True, exist_ok=True)

def save_fig(fig: plt.Figure, filename: str):
    """Save figure in output/graphs/ directory."""
    setup_style()
    path = OUTPUT_GRAPHS / filename
    fig.savefig(path, dpi=300, bbox_inches='tight')
    plt.close(fig)
    print(f"Saved graph: {path}")
