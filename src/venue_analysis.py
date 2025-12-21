from typing import Optional
import pandas as pd

def get_top_venues(matches_df: pd.DataFrame, top_n: int = 10) -> pd.Series:
    """Return most frequented host stadiums in IPL history."""
    return matches_df['venue'].value_counts().head(top_n)

def get_venue_chase_advantage(matches_df: pd.DataFrame, min_matches: int = 20) -> pd.DataFrame:
    """Analyze chasing vs defending win percentages per stadium."""
    venue_counts = matches_df['venue'].value_counts()
    top_venues = venue_counts[venue_counts >= min_matches].index
    
    records = []
    for venue in top_venues:
        v_matches = matches_df[matches_df['venue'] == venue]
        defend_wins = (v_matches['result'] == 'runs').sum()
        chase_wins = (v_matches['result'] == 'wickets').sum()
        total_decisive = defend_wins + chase_wins
        if total_decisive > 0:
            records.append({
                'venue': venue,
                'total_matches': len(v_matches),
                'chase_wins': chase_wins,
                'defend_wins': defend_wins,
                'chase_win_pct': round(chase_wins / total_decisive * 100, 2),
                'defend_win_pct': round(defend_wins / total_decisive * 100, 2)
            })
    return pd.DataFrame(records).sort_values(by='total_matches', ascending=False)
