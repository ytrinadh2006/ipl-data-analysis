from pathlib import Path
from typing import Optional, Dict, Any
import pandas as pd
import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"

# Standardizing franchise renames and historical changes
FRANCHISE_MAP = {
    "Delhi Daredevils": "Delhi Capitals",
    "Kings XI Punjab": "Punjab Kings",
    "Rising Pune Supergiants": "Rising Pune Supergiant",
    "Royal Challengers Bangalore": "Royal Challengers Bengaluru",
    "Deccan Chargers": "Sunrisers Hyderabad",
}

def load_matches_data(filepath: Optional[str] = None, normalize_teams: bool = True) -> pd.DataFrame:
    """Load and preprocess matches.csv."""
    path = Path(filepath) if filepath else DATA_DIR / "matches.csv"
    if not path.exists():
        raise FileNotFoundError(f"Matches dataset not found at: {path}")
    
    df = pd.read_csv(path)
    
    # Parse dates safely
    df['date'] = pd.to_datetime(df['date'], errors='coerce')
    
    # Standardize season (handle 2007/08 -> 2008)
    df['season'] = df['season'].astype(str).str.split('/').str[0].astype(int)
    
    # Franchise name normalization
    if normalize_teams:
        for col in ['team1', 'team2', 'toss_winner', 'winner']:
            if col in df.columns:
                df[col] = df[col].replace(FRANCHISE_MAP)
                
    return df

def load_deliveries_data(filepath: Optional[str] = None, normalize_teams: bool = True) -> pd.DataFrame:
    """Load and preprocess deliveries.csv."""
    path = Path(filepath) if filepath else DATA_DIR / "deliveries.csv"
    if not path.exists():
        raise FileNotFoundError(f"Deliveries dataset not found at: {path}")
        
    df = pd.read_csv(path)
    
    if normalize_teams:
        for col in ['batting_team', 'bowling_team']:
            if col in df.columns:
                df[col] = df[col].replace(FRANCHISE_MAP)
                
    # Add computed flags
    df['is_dot'] = (df['total_runs'] == 0).astype(int)
    df['is_four'] = (df['batsman_runs'] == 4).astype(int)
    df['is_six'] = (df['batsman_runs'] == 6).astype(int)
    df['is_boundary'] = df['is_four'] | df['is_six']
    
    # Legal ball flag (excludes wides and noballs)
    df['extras_type'] = df['extras_type'].fillna('')
    df['is_legal_ball'] = (~df['extras_type'].isin(['wides', 'noballs'])).astype(int)
    
    return df

def get_dataset_summary(matches_df: pd.DataFrame, deliveries_df: pd.DataFrame) -> Dict[str, Any]:
    """Return statistical summary of loaded IPL datasets."""
    return {
        "total_matches": len(matches_df),
        "total_deliveries": len(deliveries_df),
        "seasons_count": matches_df['season'].nunique(),
        "seasons_range": f"{matches_df['season'].min()} - {matches_df['season'].max()}",
        "unique_teams": sorted(list(matches_df['team1'].dropna().unique())),
        "total_runs": int(deliveries_df['total_runs'].sum()),
        "total_wickets": int(deliveries_df['is_wicket'].sum()),
    }
