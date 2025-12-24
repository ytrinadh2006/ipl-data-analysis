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

def plot_team_wins(matches_df: pd.DataFrame, filename: str = "team_wins.png"):
    """Bar chart of total matches won by top IPL franchises."""
    setup_style()
    wins = matches_df['winner'].value_counts().head(10)
    fig, ax = plt.subplots(figsize=(12, 6))
    colors = [TEAM_COLORS.get(team, "#7f8c8d") for team in wins.index]
    
    bars = ax.barh(wins.index[::-1], wins.values[::-1], color=colors[::-1], edgecolor='black', alpha=0.85)
    ax.set_title("Top 10 IPL Teams by Total Match Wins (2008 - 2024)", weight='bold', pad=15)
    ax.set_xlabel("Number of Wins", weight='bold')
    ax.set_ylabel("Franchise", weight='bold')
    
    for bar in bars:
        width = bar.get_width()
        ax.text(width + 1.5, bar.get_y() + bar.get_height()/2, f"{int(width)}", ha='left', va='center', weight='bold')
        
    save_fig(fig, filename)

def plot_win_percentage(matches_df: pd.DataFrame, filename: str = "win_percentage.png"):
    """Bar chart of win percentage among top teams."""
    from .team_analysis import get_team_win_percentage
    setup_style()
    df = get_team_win_percentage(matches_df).head(10)
    fig, ax = plt.subplots(figsize=(12, 6))
    colors = [TEAM_COLORS.get(team, "#3498db") for team in df.index]
    
    bars = ax.bar(df.index, df['win_percentage'], color=colors, edgecolor='black', alpha=0.85)
    ax.set_title("Win Percentage of Top IPL Franchises (Min. 50 Matches)", weight='bold', pad=15)
    ax.set_ylabel("Win %", weight='bold')
    ax.set_xticks(range(len(df)))
    ax.set_xticklabels(df.index, rotation=35, ha='right')
    ax.set_ylim(0, 70)
    
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2, height + 1, f"{height:.1f}%", ha='center', va='bottom', weight='bold')
        
    save_fig(fig, filename)

def plot_top_batsmen(deliveries_df: pd.DataFrame, filename: str = "top_batsmen.png"):
    """Bar chart of top all-time run scorers."""
    from .batsman_analysis import get_top_run_scorers
    setup_style()
    df = get_top_run_scorers(deliveries_df, top_n=10)
    fig, ax = plt.subplots(figsize=(12, 6))
    
    bars = ax.bar(df.index, df['runs'], color="#e67e22", edgecolor='black', alpha=0.85)
    ax.set_title("Top 10 All-Time Run Scorers in IPL History (Orange Cap Legends)", weight='bold', pad=15)
    ax.set_ylabel("Total Runs", weight='bold')
    ax.set_xticks(range(len(df)))
    ax.set_xticklabels(df.index, rotation=30, ha='right')
    
    for bar in bars:
        h = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2, h + 80, f"{int(h)}", ha='center', va='bottom', weight='bold')
        
    save_fig(fig, filename)

def plot_top_bowlers(deliveries_df: pd.DataFrame, filename: str = "top_bowlers.png"):
    """Bar chart of top all-time wicket takers."""
    from .bowler_analysis import get_top_wicket_takers
    setup_style()
    df = get_top_wicket_takers(deliveries_df, top_n=10)
    fig, ax = plt.subplots(figsize=(12, 6))
    
    bars = ax.bar(df.index, df['wickets'], color="#8e44ad", edgecolor='black', alpha=0.85)
    ax.set_title("Top 10 All-Time Wicket Takers in IPL History (Purple Cap Titans)", weight='bold', pad=15)
    ax.set_ylabel("Total Wickets", weight='bold')
    ax.set_xticks(range(len(df)))
    ax.set_xticklabels(df.index, rotation=30, ha='right')
    
    for bar in bars:
        h = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2, h + 2, f"{int(h)}", ha='center', va='bottom', weight='bold')
        
    save_fig(fig, filename)

def plot_batsman_efficiency(deliveries_df: pd.DataFrame, filename: str = "batsman_efficiency.png"):
    """Scatter plot of batsman average vs strike rate."""
    setup_style()
    runs = deliveries_df.groupby('batter')['batsman_runs'].sum()
    balls = deliveries_df[deliveries_df['extras_type'] != 'wides'].groupby('batter')['ball'].count()
    dismissals = deliveries_df[deliveries_df['player_dismissed'].notna()].groupby('player_dismissed')['match_id'].count()
    
    df = pd.DataFrame({'runs': runs, 'balls': balls, 'dismissals': dismissals}).fillna(1)
    df = df[df['runs'] >= 2000]
    df['strike_rate'] = (df['runs'] / df['balls'] * 100).round(2)
    df['average'] = (df['runs'] / df['dismissals']).round(2)
    
    fig, ax = plt.subplots(figsize=(11, 7))
    scatter = ax.scatter(df['average'], df['strike_rate'], s=df['runs']/20, c=df['runs'], cmap='viridis', alpha=0.8, edgecolors='black')
    cbar = plt.colorbar(scatter, ax=ax)
    cbar.set_label('Total Career Runs', weight='bold')
    
    for batter in ['V Kohli', 'MS Dhoni', 'AB de Villiers', 'CH Gayle', 'DA Warner', 'RG Sharma', 'SK Raina', 'KL Rahul']:
        if batter in df.index:
            ax.annotate(batter, (df.loc[batter, 'average'] + 0.5, df.loc[batter, 'strike_rate'] + 0.5), weight='bold', fontsize=9)
            
    ax.set_title("Batsman Efficiency: Batting Average vs Strike Rate (Min. 2000 Runs)", weight='bold', pad=15)
    ax.set_xlabel("Batting Average (Runs / Dismissal)", weight='bold')
    ax.set_ylabel("Batting Strike Rate (Runs / 100 Balls)", weight='bold')
    save_fig(fig, filename)

def plot_toss_impact(matches_df: pd.DataFrame, filename: str = "toss_impact.png"):
    """Pie chart showing toss win vs match win conversion."""
    from .toss_impact import get_toss_win_match_win_correlation
    setup_style()
    corr = get_toss_win_match_win_correlation(matches_df)
    toss_win_match_win = corr['toss_and_match_wins']
    toss_win_match_lose = corr['total_matches'] - toss_win_match_win
    
    fig, ax = plt.subplots(figsize=(8, 8))
    labels = ['Toss Winner Won Match', 'Toss Winner Lost Match']
    values = [toss_win_match_win, toss_win_match_lose]
    colors = ['#2ecc71', '#e74c3c']
    
    wedges, texts, autotexts = ax.pie(values, labels=labels, autopct='%1.1f%%', startangle=140, colors=colors, explode=(0.04, 0), textprops={'weight': 'bold'})
    ax.set_title("Impact of Winning Toss on Match Outcome in IPL", weight='bold', pad=15)
    save_fig(fig, filename)

def plot_venue_analysis(matches_df: pd.DataFrame, filename: str = "venue_analysis.png"):
    """Bar chart comparing chasing vs defending advantages across grounds."""
    from .venue_analysis import get_venue_chase_advantage
    setup_style()
    df = get_venue_chase_advantage(matches_df, min_matches=25).head(8)
    fig, ax = plt.subplots(figsize=(12, 6))
    
    x = range(len(df))
    width = 0.35
    ax.bar([i - width/2 for i in x], df['chase_win_pct'], width=width, label='Chasing Wins %', color='#3498db', edgecolor='black')
    ax.bar([i + width/2 for i in x], df['defend_win_pct'], width=width, label='Defending Wins %', color='#e67e22', edgecolor='black')
    
    ax.set_xticks(list(x))
    ax.set_xticklabels([v.split(',')[0] for v in df['venue']], rotation=30, ha='right')
    ax.set_title("Chasing vs Defending Win % across Major Stadiums", weight='bold', pad=15)
    ax.set_ylabel("Win Percentage (%)", weight='bold')
    ax.legend()
    save_fig(fig, filename)

def generate_all_plots(matches_df: pd.DataFrame, deliveries_df: pd.DataFrame):
    """Generate full collection of analytical figures."""
    plot_team_wins(matches_df)
    plot_win_percentage(matches_df)
    plot_top_batsmen(deliveries_df)
    plot_top_bowlers(deliveries_df)
    plot_batsman_efficiency(deliveries_df)
    plot_toss_impact(matches_df)
    plot_venue_analysis(matches_df)
    print("All visualizations generated successfully.")
