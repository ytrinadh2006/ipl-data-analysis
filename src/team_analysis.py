from typing import Dict, Any
import pandas as pd

def get_team_win_counts(matches_df: pd.DataFrame) -> pd.Series:
    """Return total win counts for each franchise."""
    return matches_df['winner'].value_counts()

def get_team_win_percentage(matches_df: pd.DataFrame) -> pd.DataFrame:
    """Calculate win percentage for each franchise."""
    matches_played = pd.concat([matches_df['team1'], matches_df['team2']]).value_counts()
    wins = matches_df['winner'].value_counts()
    
    df = pd.DataFrame({'played': matches_played, 'won': wins}).fillna(0)
    df['lost'] = df['played'] - df['won']
    df['win_percentage'] = (df['won'] / df['played'] * 100).round(2)
    return df.sort_values(by='won', ascending=False)

def get_season_match_trends(matches_df: pd.DataFrame) -> pd.Series:
    """Return number of matches played per IPL season."""
    return matches_df['season'].value_counts().sort_index()

if __name__ == "__main__":
    from src.data_loader import load_matches_data
    df = load_matches_data()
    print("Team Wins Summary:
", get_team_win_counts(df).head(5))
    print("
Win Percentages:
", get_team_win_percentage(df).head(5))
