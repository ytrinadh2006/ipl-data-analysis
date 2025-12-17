from typing import Dict, Any, List, Tuple
import pandas as pd

def get_head_to_head(matches_df: pd.DataFrame, team1: str, team2: str) -> Dict[str, Any]:
    """Analyze head-to-head match records between two franchises."""
    cond = ((matches_df['team1'] == team1) & (matches_df['team2'] == team2)) |            ((matches_df['team1'] == team2) & (matches_df['team2'] == team1))
    h2h_matches = matches_df[cond]
    
    total = len(h2h_matches)
    team1_wins = (h2h_matches['winner'] == team1).sum()
    team2_wins = (h2h_matches['winner'] == team2).sum()
    ties_or_no_result = total - (team1_wins + team2_wins)
    
    return {
        'team1': team1,
        'team2': team2,
        'total_matches': int(total),
        'team1_wins': int(team1_wins),
        'team2_wins': int(team2_wins),
        'other_results': int(ties_or_no_result),
        'team1_win_pct': round((team1_wins / total * 100), 2) if total else 0.0,
        'team2_win_pct': round((team2_wins / total * 100), 2) if total else 0.0
    }

def get_top_rivalries_summary(matches_df: pd.DataFrame) -> pd.DataFrame:
    """Return summary for famous marquee rivalries in IPL."""
    rivalry_pairs = [
        ("Mumbai Indians", "Chennai Super Kings"),
        ("Royal Challengers Bengaluru", "Kolkata Knight Riders"),
        ("Chennai Super Kings", "Royal Challengers Bengaluru"),
        ("Mumbai Indians", "Kolkata Knight Riders"),
        ("Rajasthan Royals", "Punjab Kings"),
        ("Delhi Capitals", "Sunrisers Hyderabad")
    ]
    records = []
    for t1, t2 in rivalry_pairs:
        stats = get_head_to_head(matches_df, t1, t2)
        records.append({
            'Rivalry': f"{t1} vs {t2}",
            'Matches': stats['total_matches'],
            f'{t1} Wins': stats['team1_wins'],
            f'{t2} Wins': stats['team2_wins'],
            'Leader': t1 if stats['team1_wins'] > stats['team2_wins'] else (t2 if stats['team2_wins'] > stats['team1_wins'] else 'Tied')
        })
    return pd.DataFrame(records)
