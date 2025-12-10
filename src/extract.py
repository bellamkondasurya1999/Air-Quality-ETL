# src/extract.py

import requests
from typing import Dict, Any, List, Optional
from .config import BASE_URL, DEFAULT_HOURLY_VARS

def build_params(latitude: float,
                 longitude: float,
                 hourly_vars: Optional[List[str]] = None) -> Dict[str, Any]:
    """
    Build API request parameters for Open-Meteo Air Quality API.
    
    Args:
        latitude: Geographic latitude (-90 to 90)
        longitude: Geographic longitude (-180 to 180)
        hourly_vars: List of hourly variables to request
    
    Returns:
        Dictionary of API parameters
    """
    if hourly_vars is None:
        hourly_vars = DEFAULT_HOURLY_VARS
    
    if not hourly_vars:
        raise ValueError("At least one hourly variable must be specified")
    
    # Validate coordinates
    if not -90 <= latitude <= 90:
        raise ValueError(f"Latitude must be between -90 and 90, got {latitude}")
    if not -180 <= longitude <= 180:
        raise ValueError(f"Longitude must be between -180 and 180, got {longitude}")

    return {
        "latitude": latitude,
        "longitude": longitude,
        "hourly": ",".join(hourly_vars)
        # You can add start_date / end_date here later if you want
    }

def fetch_air_quality(latitude: float,
                      longitude: float,
                      hourly_vars: Optional[List[str]] = None) -> Dict[str, Any]:
    """
    Fetch air quality data from Open-Meteo API.
    
    Args:
        latitude: Geographic latitude
        longitude: Geographic longitude
        hourly_vars: List of hourly variables to request
    
    Returns:
        JSON response as dictionary
    
    Raises:
        requests.RequestException: For HTTP errors or network issues
        ValueError: For invalid parameters
    """
    params = build_params(latitude, longitude, hourly_vars)

    try:
        response = requests.get(BASE_URL, params=params, timeout=10)
        response.raise_for_status()  # will throw if non-200
        
        data = response.json()
        
        # Basic validation of response structure
        if "hourly" not in data:
            raise ValueError("API response missing 'hourly' key")
        
        return data
    
    except requests.Timeout:
        raise requests.RequestException("API request timed out after 10 seconds")
    except requests.ConnectionError as e:
        raise requests.RequestException(f"Failed to connect to API: {e}")
    except requests.HTTPError as e:
        status_code = response.status_code if 'response' in locals() else 'unknown'
        raise requests.RequestException(f"API returned error {status_code}: {e}")
