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

def get_chase_vs_defend_stats(matches_df: pd.DataFrame) -> Dict[str, Any]:
    """Compute overall win rates for defending vs chasing totals."""
    valid = matches_df[matches_df['result'].isin(['runs', 'wickets'])]
    defended = (valid['result'] == 'runs').sum()
    chased = (valid['result'] == 'wickets').sum()
    total = defended + chased
    return {
        'defended_wins': int(defended),
        'chased_wins': int(chased),
        'defended_pct': round(defended / total * 100, 2) if total else 0.0,
        'chased_pct': round(chased / total * 100, 2) if total else 0.0,
        'total_decisive_matches': int(total)
    }

def get_team_defend_vs_chase_breakdown(matches_df: pd.DataFrame) -> pd.DataFrame:
    """Break down defending vs chasing wins for each franchise."""
    teams = matches_df['winner'].dropna().unique()
    records = []
    for team in teams:
        team_wins = matches_df[matches_df['winner'] == team]
        defend_wins = (team_wins['result'] == 'runs').sum()
        chase_wins = (team_wins['result'] == 'wickets').sum()
        records.append({
            'team': team,
            'defend_wins': defend_wins,
            'chase_wins': chase_wins,
            'total_wins': defend_wins + chase_wins,
            'defend_ratio': round(defend_wins / (defend_wins + chase_wins) * 100, 1) if (defend_wins + chase_wins) else 0.0
        })
    return pd.DataFrame(records).sort_values(by='total_wins', ascending=False).reset_index(drop=True)
