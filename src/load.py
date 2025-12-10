# src/load.py

import os
from datetime import datetime
from typing import Tuple
import pandas as pd
from .config import OUTPUT_DIR

def ensure_output_dir() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)

def save_dataframes(hourly_df: pd.DataFrame,
                    daily_df: pd.DataFrame) -> Tuple[str, str]:
    """
    Save hourly and daily data as CSV files.
    Returns (hourly_path, daily_path).
    """
    ensure_output_dir()
    timestamp = datetime.utcnow().strftime("%Y%m%dT%H%M%SZ")

    hourly_path = os.path.join(OUTPUT_DIR, f"hourly_air_quality_{timestamp}.csv")
    daily_path = os.path.join(OUTPUT_DIR, f"daily_air_quality_{timestamp}.csv")

    hourly_df.to_csv(hourly_path, index=False)
    daily_df.to_csv(daily_path, index=False)

    return hourly_path, daily_path
