# Serverless Air Quality ETL Pipeline

A production-style ETL (Extract, Transform, Load) pipeline built with Python that demonstrates real-world data engineering practices using a serverless architecture pattern.

## Overview

This project implements an event-driven ETL pipeline that ingests air quality and pollen data from the [Open-Meteo Air Quality API](https://open-meteo.com/), transforms raw JSON responses into structured datasets using Pandas, and persists both hourly and daily aggregated outputs. The design mirrors production data pipelines that are stateless, event-driven, and optimized for reliability.

## Key Features

- **Modular Architecture**: Clean separation of Extract, Transform, and Load logic
- **Dynamic Data Handling**: Automatically processes any hourly variables returned by the API (not hardcoded)
- **Data Validation**: Input validation, error handling, and graceful failure management
- **Time-Series Processing**: Converts hourly measurements into daily aggregated statistics
- **Serverless-Ready**: Lambda-style handler function for cloud deployment
- **Production Best Practices**: Proper error handling, logging, and configuration management

## Architecture

```
┌─────────┐     ┌──────────┐     ┌───────────┐     ┌────────┐
│  Event  │ --> │ Extract  │ --> │ Transform │ --> │  Load  │
│ (Lambda)│     │   API    │     │  Pandas   │     │  CSV   │
└─────────┘     └──────────┘     └───────────┘     └────────┘
```

### Components

- **Extract** (`src/extract.py`): Fetches data from Open-Meteo API with configurable coordinates and variables
- **Transform** (`src/transform.py`): Converts JSON to Pandas DataFrames and computes daily aggregations
- **Load** (`src/load.py`): Persists data as timestamped CSV files
- **Handler** (`src/handler.py`): Orchestrates the pipeline with metrics and error handling

## Tech Stack

- **Python 3.8+**
- **Pandas**: Data manipulation and aggregation
- **Requests**: HTTP client for API calls
- **NumPy**: Numerical operations

## Installation

```bash
# Clone the repository
git clone <repository-url>
cd air-quality-ETL

# Install dependencies
pip install -r requirements.txt
```

## Usage

### Run with default configuration

```bash
python -m src.handler
```

### Custom event payload

Create a JSON file or pass a dictionary with:
- `latitude`: Geographic latitude (-90 to 90)
- `longitude`: Geographic longitude (-180 to 180)
- `hourly_vars`: List of hourly variables to fetch (e.g., `["birch_pollen", "grass_pollen"]`)

Example (`sample_event.json`):
```json
{
  "latitude": 52.52,
  "longitude": 13.41,
  "hourly_vars": ["birch_pollen", "grass_pollen"]
}
```

### Programmatic usage

```python
from src.handler import lambda_handler

event = {
    "latitude": 52.52,
    "longitude": 13.41,
    "hourly_vars": ["birch_pollen", "grass_pollen"]
}

result = lambda_handler(event)
print(result)
```

## Output

The pipeline generates two CSV files in the `data/` directory:

1. **Hourly data**: Raw hourly measurements with timestamps
2. **Daily data**: Aggregated daily means for all numeric variables

Files are timestamped (e.g., `hourly_air_quality_20251210T182133Z.csv`) to prevent overwrites.

## Response Format

```json
{
  "status": "success",
  "rows_hourly": 120,
  "rows_daily": 5,
  "duration_ms": 546,
  "hourly_output": "data/hourly_air_quality_20251210T182133Z.csv",
  "daily_output": "data/daily_air_quality_20251210T182133Z.csv"
}
```

## Project Structure

```
air-quality-ETL/
├── src/
│   ├── __init__.py          # Package initialization
│   ├── config.py            # Configuration constants
│   ├── extract.py           # API data extraction
│   ├── transform.py         # Data transformation logic
│   ├── load.py              # Data persistence
│   └── handler.py           # Main Lambda-style handler
├── data/                    # Output directory (CSV files)
├── requirements.txt         # Python dependencies
├── sample_event.json        # Example event payload
└── readme.md               # This file
```

## Error Handling

The pipeline includes comprehensive error handling for:
- Invalid coordinates
- API connection failures
- Missing or malformed API responses
- Data validation errors

All errors are caught and returned in a structured format suitable for monitoring and logging systems.

## Design Decisions

- **Dynamic Variable Handling**: The transform step dynamically processes any variables returned by the API, making it adaptable to schema changes
- **Stateless Design**: No reliance on external state, making it suitable for serverless environments
- **Timestamped Outputs**: Prevents data loss from overwrites and enables historical tracking
- **Production-Ready**: Version-pinned dependencies, proper error handling, and structured logging

## Future Enhancements

- Database integration (PostgreSQL, Redshift)
- Cloud storage integration (S3, Azure Blob)
- Streaming support (Kafka, Kinesis)
- Data quality checks and validation rules
- Unit and integration tests
- CI/CD pipeline configuration
