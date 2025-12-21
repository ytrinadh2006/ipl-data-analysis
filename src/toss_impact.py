from typing import Dict, Any
import pandas as pd

def get_toss_decision_distribution(matches_df: pd.DataFrame) -> Dict[str, Any]:
    """Analyze overall preference for batting vs fielding at the toss."""
    counts = matches_df['toss_decision'].value_counts()
    total = len(matches_df)
    return {
        'field_count': int(counts.get('field', 0)),
        'bat_count': int(counts.get('bat', 0)),
        'field_pct': round(counts.get('field', 0) / total * 100, 2),
        'bat_pct': round(counts.get('bat', 0) / total * 100, 2)
    }

def get_toss_win_match_win_correlation(matches_df: pd.DataFrame) -> Dict[str, Any]:
    """Calculate correlation between winning the toss and winning the match."""
    toss_and_match_winner = (matches_df['toss_winner'] == matches_df['winner']).sum()
    total_matches = matches_df['winner'].notna().sum()
    
    pct = round(toss_and_match_winner / total_matches * 100, 2)
    return {
        'toss_and_match_wins': int(toss_and_match_winner),
        'total_matches': int(total_matches),
        'correlation_pct': pct
    }

def get_season_wise_toss_decision(matches_df: pd.DataFrame) -> pd.DataFrame:
    """Track evolution of toss choices across IPL seasons."""
    grouped = matches_df.groupby(['season', 'toss_decision'])['id'].count().unstack().fillna(0)
    grouped['field_preference_pct'] = (grouped['field'] / (grouped['field'] + grouped['bat']) * 100).round(2)
    return grouped
