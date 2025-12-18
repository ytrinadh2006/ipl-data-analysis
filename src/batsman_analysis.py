from typing import Optional
import pandas as pd
import numpy as np

def get_top_run_scorers(deliveries_df: pd.DataFrame, top_n: int = 10) -> pd.DataFrame:
    """Return the all-time top run scorers in IPL history."""
    grouped = deliveries_df.groupby('batter')
    runs = grouped['batsman_runs'].sum()
    balls = deliveries_df[deliveries_df['extras_type'] != 'wides'].groupby('batter')['ball'].count()
    fours = deliveries_df[deliveries_df['batsman_runs'] == 4].groupby('batter')['batsman_runs'].count()
    sixes = deliveries_df[deliveries_df['batsman_runs'] == 6].groupby('batter')['batsman_runs'].count()
    
    df = pd.DataFrame({
        'runs': runs,
        'balls_faced': balls,
        'fours': fours,
        'sixes': sixes
    }).fillna(0)
    
    df['fours'] = df['fours'].astype(int)
    df['sixes'] = df['sixes'].astype(int)
    df['strike_rate'] = (df['runs'] / df['balls_faced'] * 100).round(2)
    df['boundary_runs'] = (df['fours'] * 4) + (df['sixes'] * 6)
    df['boundary_pct'] = (df['boundary_runs'] / df['runs'] * 100).round(2)
    
    return df.sort_values(by='runs', ascending=False).head(top_n)

def get_boundary_hitters(deliveries_df: pd.DataFrame, top_n: int = 10) -> pd.DataFrame:
    """Find batsmen with the highest number of boundaries (4s and 6s)."""
    fours = deliveries_df[deliveries_df['batsman_runs'] == 4].groupby('batter')['ball'].count()
    sixes = deliveries_df[deliveries_df['batsman_runs'] == 6].groupby('batter')['ball'].count()
    
    df = pd.DataFrame({'fours': fours, 'sixes': sixes}).fillna(0).astype(int)
    df['total_boundaries'] = df['fours'] + df['sixes']
    return df.sort_values(by='total_boundaries', ascending=False).head(top_n)
