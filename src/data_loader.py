"""
Data loader module for IPL dataset.
Handles loading matches and deliveries with schema validation and franchise normalization.
"""
from pathlib import Path
from typing import Optional, Tuple, Dict, Any
import pandas as pd
import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"

# Standardizing franchise renames and historical changes
FRANCHISE_MAP: Dict[str, str] = {
    "Delhi Daredevils": "Delhi Capitals",
    "Kings XI Punjab": "Punjab Kings",
    "Rising Pune Supergiants": "Rising Pune Supergiant",
    "Royal Challengers Bangalore": "Royal Challengers Bengaluru",
    "Deccan Chargers": "Sunrisers Hyderabad",
}

_MATCHES_CACHE: Optional[pd.DataFrame] = None
_DELIVERIES_CACHE: Optional[pd.DataFrame] = None

def load_matches_data(filepath: Optional[str] = None, normalize_teams: bool = True, use_cache: bool = True) -> pd.DataFrame:
    """
    Load and preprocess matches.csv with caching support.
    
    Args:
        filepath: Custom path to matches CSV file.
        normalize_teams: Whether to map re-branded franchises to current names.
        use_cache: Cache in-memory to prevent repeated disk reads.
    """
    global _MATCHES_CACHE
    if use_cache and _MATCHES_CACHE is not None and filepath is None:
        return _MATCHES_CACHE.copy()
        
    path = Path(filepath) if filepath else DATA_DIR / "matches.csv"
    if not path.exists():
        raise FileNotFoundError(f"Matches dataset not found at: {path}")
    
    df = pd.read_csv(path)
    df['date'] = pd.to_datetime(df['date'], errors='coerce')
    df['season'] = df['season'].astype(str).str.split('/').str[0].astype(int)
    
    if normalize_teams:
        for col in ['team1', 'team2', 'toss_winner', 'winner']:
            if col in df.columns:
                df[col] = df[col].replace(FRANCHISE_MAP)
                
    if use_cache and filepath is None:
        _MATCHES_CACHE = df.copy()
        
    return df

def load_deliveries_data(filepath: Optional[str] = None, normalize_teams: bool = True, use_cache: bool = True) -> pd.DataFrame:
    """
    Load and preprocess deliveries.csv with caching support.
    
    Args:
        filepath: Custom path to deliveries CSV file.
        normalize_teams: Whether to map re-branded franchises.
        use_cache: Cache in-memory for faster repetitive computations.
    """
    global _DELIVERIES_CACHE
    if use_cache and _DELIVERIES_CACHE is not None and filepath is None:
        return _DELIVERIES_CACHE.copy()
        
    path = Path(filepath) if filepath else DATA_DIR / "deliveries.csv"
    if not path.exists():
        raise FileNotFoundError(f"Deliveries dataset not found at: {path}")
        
    df = pd.read_csv(path)
    
    if normalize_teams:
        for col in ['batting_team', 'bowling_team']:
            if col in df.columns:
                df[col] = df[col].replace(FRANCHISE_MAP)
                
    df['is_dot'] = (df['total_runs'] == 0).astype(int)
    df['is_four'] = (df['batsman_runs'] == 4).astype(int)
    df['is_six'] = (df['batsman_runs'] == 6).astype(int)
    df['is_boundary'] = df['is_four'] | df['is_six']
    
    df['extras_type'] = df['extras_type'].fillna('')
    df['is_legal_ball'] = (~df['extras_type'].isin(['wides', 'noballs'])).astype(int)
    
    if use_cache and filepath is None:
        _DELIVERIES_CACHE = df.copy()
        
    return df

def get_dataset_summary(matches_df: pd.DataFrame, deliveries_df: pd.DataFrame) -> Dict[str, Any]:
    """Return statistical summary of loaded IPL datasets."""
    return {
        "total_matches": len(matches_df),
        "total_deliveries": len(deliveries_df),
        "seasons_count": int(matches_df['season'].nunique()),
        "seasons_range": f"{matches_df['season'].min()} - {matches_df['season'].max()}",
        "unique_teams": sorted(list(matches_df['team1'].dropna().unique())),
        "total_runs": int(deliveries_df['total_runs'].sum()),
        "total_wickets": int(deliveries_df['is_wicket'].sum()),
    }
