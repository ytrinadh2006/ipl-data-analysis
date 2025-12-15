from pathlib import Path
from typing import Optional
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"

def load_matches_data(filepath: Optional[str] = None) -> pd.DataFrame:
    """Load matches.csv into a pandas DataFrame."""
    path = Path(filepath) if filepath else DATA_DIR / "matches.csv"
    if not path.exists():
        raise FileNotFoundError(f"Matches dataset not found at: {path}")
    return pd.read_csv(path)

def load_deliveries_data(filepath: Optional[str] = None) -> pd.DataFrame:
    """Load deliveries.csv into a pandas DataFrame."""
    path = Path(filepath) if filepath else DATA_DIR / "deliveries.csv"
    if not path.exists():
        raise FileNotFoundError(f"Deliveries dataset not found at: {path}")
    return pd.read_csv(path)

if __name__ == "__main__":
    m = load_matches_data()
    d = load_deliveries_data()
    print(f"Loaded {len(m)} matches and {len(d)} deliveries successfully.")
