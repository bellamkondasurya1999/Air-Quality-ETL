# src/transform.py

from typing import Dict, Any, Tuple, List
import pandas as pd

def hourly_to_dataframe(raw: Dict[str, Any]) -> pd.DataFrame:
    """
    Convert Open-Meteo hourly JSON into a tidy DataFrame.
    Dynamically handles any hourly variables returned by the API.
    Expected structure:
      raw["hourly"]["time"], raw["hourly"][variable_name], ...
    """
    hourly = raw.get("hourly", {})
    times = hourly.get("time", [])

    if not times:
        raise ValueError("No hourly time data found in response")

    # Build DataFrame starting with time
    data = {"time": pd.to_datetime(times)}
    num_records = len(times)

    # Dynamically extract all hourly variables (exclude "time" itself)
    for key, values in hourly.items():
        if key != "time":
            # Handle missing or empty data gracefully
            if values and len(values) == num_records:
                data[key] = values
            else:
                # Fill with None if data is missing or incomplete
                data[key] = [None] * num_records

    df = pd.DataFrame(data)
    
    # Validate that we have at least one data column besides time
    if len(df.columns) <= 1:
        raise ValueError("No hourly variables found in API response")

    return df

def compute_daily_stats(df: pd.DataFrame) -> pd.DataFrame:
    """
    Compute daily mean values for all numeric columns (excluding time).
    Renames columns to include '_mean' suffix.
    """
    df = df.copy()
    df["date"] = df["time"].dt.date

    # Identify numeric columns (exclude time and date)
    numeric_cols = df.select_dtypes(include=["number"]).columns.tolist()
    
    if not numeric_cols:
        # If no numeric columns, return empty daily DataFrame with date
        return pd.DataFrame({"date": df["date"].unique()})

    # Group by date and compute means for all numeric columns
    daily = df.groupby("date", as_index=False)[numeric_cols].mean(numeric_only=True)
    
    # Rename columns to indicate they are means
    rename_dict = {col: f"{col}_mean" for col in numeric_cols}
    daily = daily.rename(columns=rename_dict)

    return daily

def transform(raw: Dict[str, Any]) -> Tuple[pd.DataFrame, pd.DataFrame]:
    """
    Full transform step: hourly dataframe + daily stats.
    Returns (hourly_df, daily_df)
    """
    hourly_df = hourly_to_dataframe(raw)
    daily_df = compute_daily_stats(hourly_df)
    return hourly_df, daily_df
