# src/handler.py

import json
import time
from typing import Any, Dict, Optional

from .config import DEFAULT_LATITUDE, DEFAULT_LONGITUDE, DEFAULT_HOURLY_VARS
from .extract import fetch_air_quality
from .transform import transform
from .load import save_dataframes

def lambda_handler(event: Dict[str, Any], context: Optional[Any] = None) -> Dict[str, Any]:
    """
    Lambda-style handler.
    'event' can contain:
      - latitude
      - longitude
      - hourly_vars: list of strings
    """
    start = time.time()

    latitude = float(event.get("latitude", DEFAULT_LATITUDE))
    longitude = float(event.get("longitude", DEFAULT_LONGITUDE))
    hourly_vars = event.get("hourly_vars", DEFAULT_HOURLY_VARS)

    try:
        raw = fetch_air_quality(latitude, longitude, hourly_vars)
        hourly_df, daily_df = transform(raw)
        hourly_path, daily_path = save_dataframes(hourly_df, daily_df)

        duration_ms = int((time.time() - start) * 1000)

        return {
            "status": "success",
            "rows_hourly": int(len(hourly_df)),
            "rows_daily": int(len(daily_df)),
            "duration_ms": duration_ms,
            "hourly_output": hourly_path,
            "daily_output": daily_path,
        }

    except Exception as e:
        duration_ms = int((time.time() - start) * 1000)
        # In a real Lambda, you’d log this to CloudWatch
        return {
            "status": "error",
            "error": str(e),
            "duration_ms": duration_ms,
        }

if __name__ == "__main__":
    # Simple local test runner
    test_event = {
        "latitude": DEFAULT_LATITUDE,
        "longitude": DEFAULT_LONGITUDE,
        "hourly_vars": DEFAULT_HOURLY_VARS,
    }
    result = lambda_handler(test_event, None)
    print(json.dumps(result, indent=2))
