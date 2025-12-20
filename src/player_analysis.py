from typing import Optional
import pandas as pd
from .batsman_analysis import get_top_run_scorers
from .bowler_analysis import get_top_wicket_takers, VALID_DISMISSALS

def get_most_player_of_match(matches_df: pd.DataFrame, top_n: int = 10) -> pd.Series:
    """Return players with the most Player of the Match awards."""
    return matches_df['player_of_match'].value_counts().head(top_n)

def get_all_rounders(deliveries_df: pd.DataFrame, min_runs: int = 1000, min_wickets: int = 30) -> pd.DataFrame:
    """Identify premier all-rounders meeting run and wicket thresholds."""
    runs = deliveries_df.groupby('batter')['batsman_runs'].sum()
    bowler_wkts = deliveries_df[deliveries_df['dismissal_kind'].isin(VALID_DISMISSALS)]
    wickets = bowler_wkts.groupby('bowler')['is_wicket'].count()
    
    df = pd.DataFrame({'runs': runs, 'wickets': wickets}).dropna()
    df = df[(df['runs'] >= min_runs) & (df['wickets'] >= min_wickets)]
    df['all_round_index'] = (df['runs'] * 0.1) + (df['wickets'] * 2.0)
    return df.sort_values(by='all_round_index', ascending=False)
