import pandas as pd
import numpy as np

def assign_phase(over: int) -> str:
    """Assign T20 match phase based on over number (0-indexed)."""
    if over < 6:
        return 'Powerplay (0-5)'
    elif over < 15:
        return 'Middle Overs (6-14)'
    else:
        return 'Death Overs (15-19)'

def get_phase_summary(deliveries_df: pd.DataFrame) -> pd.DataFrame:
    """Return runs, wickets, and run rate distribution across match phases."""
    df = deliveries_df.copy()
    df['phase'] = df['over'].apply(assign_phase)
    
    legal = df[~df['extras_type'].isin(['wides', 'noballs'])]
    
    runs = df.groupby('phase')['total_runs'].sum()
    legal_balls = legal.groupby('phase')['ball'].count()
    wickets = df[df['is_wicket'] == 1].groupby('phase')['is_wicket'].count()
    dots = df[df['total_runs'] == 0].groupby('phase')['ball'].count()
    boundaries = df[df['batsman_runs'].isin([4, 6])].groupby('phase')['ball'].count()
    
    res = pd.DataFrame({
        'runs': runs,
        'legal_overs': (legal_balls / 6).round(1),
        'wickets': wickets,
        'run_rate': (runs / (legal_balls / 6)).round(2),
        'dot_ball_pct': (dots / legal_balls * 100).round(2),
        'boundary_frequency_balls': (legal_balls / boundaries).round(2)
    })
    return res

def get_death_overs_batsmen(deliveries_df: pd.DataFrame, min_balls: int = 150, top_n: int = 10) -> pd.DataFrame:
    """Find most explosive batsmen during death overs (overs 16-20)."""
    death_df = deliveries_df[deliveries_df['over'] >= 15]
    runs = death_df.groupby('batter')['batsman_runs'].sum()
    balls = death_df[death_df['extras_type'] != 'wides'].groupby('batter')['ball'].count()
    sixes = death_df[death_df['batsman_runs'] == 6].groupby('batter')['batsman_runs'].count()
    
    df = pd.DataFrame({'runs': runs, 'balls': balls, 'sixes': sixes}).fillna(0)
    df = df[df['balls'] >= min_balls]
    df['strike_rate'] = (df['runs'] / df['balls'] * 100).round(2)
    return df.sort_values(by='strike_rate', ascending=False).head(top_n)
