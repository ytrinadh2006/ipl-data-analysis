from typing import Optional
import pandas as pd
import numpy as np

VALID_DISMISSALS = ['bowled', 'caught', 'caught and bowled', 'lbw', 'stumped', 'hit wicket']

def get_top_wicket_takers(deliveries_df: pd.DataFrame, top_n: int = 10) -> pd.DataFrame:
    """Return all-time leading wicket takers in IPL."""
    bowler_wkts = deliveries_df[deliveries_df['dismissal_kind'].isin(VALID_DISMISSALS)]
    wickets = bowler_wkts.groupby('bowler')['is_wicket'].count()
    
    legal_deliveries = deliveries_df[~deliveries_df['extras_type'].isin(['wides', 'noballs'])]
    balls = legal_deliveries.groupby('bowler')['ball'].count()
    
    runs_conceded = deliveries_df[~deliveries_df['extras_type'].isin(['legbyes', 'byes', 'penalty'])].groupby('bowler')['total_runs'].sum()
    
    df = pd.DataFrame({'wickets': wickets, 'balls': balls, 'runs_conceded': runs_conceded}).fillna(0)
    df['overs'] = (df['balls'] / 6).round(1)
    df['economy'] = (df['runs_conceded'] / (df['balls'] / 6)).round(2)
    df['strike_rate'] = (df['balls'] / df['wickets'].replace(0, np.nan)).round(2)
    df['bowling_average'] = (df['runs_conceded'] / df['wickets'].replace(0, np.nan)).round(2)
    
    return df.sort_values(by='wickets', ascending=False).head(top_n)

def get_bowler_economy_rates(deliveries_df: pd.DataFrame, min_overs: int = 50, top_n: int = 10) -> pd.DataFrame:
    """Return most economical bowlers with minimum overs bowled."""
    legal_deliveries = deliveries_df[~deliveries_df['extras_type'].isin(['wides', 'noballs'])]
    balls = legal_deliveries.groupby('bowler')['ball'].count()
    runs_conceded = deliveries_df[~deliveries_df['extras_type'].isin(['legbyes', 'byes', 'penalty'])].groupby('bowler')['total_runs'].sum()
    
    df = pd.DataFrame({'balls': balls, 'runs_conceded': runs_conceded}).dropna()
    df['overs'] = df['balls'] / 6
    df = df[df['overs'] >= min_overs]
    df['economy'] = (df['runs_conceded'] / df['overs']).round(2)
    return df.sort_values(by='economy', ascending=True).head(top_n)

def get_best_bowling_figures(deliveries_df: pd.DataFrame, top_n: int = 10) -> pd.DataFrame:
    """Find best match bowling figures (wickets / runs conceded)."""
    bowler_wkts = deliveries_df[deliveries_df['dismissal_kind'].isin(VALID_DISMISSALS)]
    wkts_per_match = bowler_wkts.groupby(['match_id', 'bowler'])['is_wicket'].count().reset_index()
    
    runs_per_match = deliveries_df[~deliveries_df['extras_type'].isin(['legbyes', 'byes', 'penalty'])].groupby(['match_id', 'bowler'])['total_runs'].sum().reset_index()
    
    merged = pd.merge(wkts_per_match, runs_per_match, on=['match_id', 'bowler'])
    merged.columns = ['match_id', 'bowler', 'wickets', 'runs_conceded']
    
    return merged.sort_values(by=['wickets', 'runs_conceded'], ascending=[False, True]).head(top_n).reset_index(drop=True)
