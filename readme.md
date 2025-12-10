# Serverless Air Quality ETL (Open-Meteo + Python)

This project implements a production-style ETL pipeline using a serverless (AWS Lambda–style) architecture in Python.

It ingests air quality and pollen data from the public [Open-Meteo Air Quality API](https://open-meteo.com/), transforms it with Pandas into tidy hourly and daily datasets, and saves the outputs as CSV files with basic logging and metrics.

## What it does

- Calls a public REST API for air quality / pollen data
- Converts hourly JSON responses into a structured Pandas DataFrame
- Computes daily mean pollen values (birch and grass)
- Saves both hourly and daily datasets to disk with timestamped filenames
- Follows a `lambda_handler(event, context)` pattern similar to AWS Lambda functions

## Tech stack

- Python
- Pandas / NumPy
- Requests (HTTP client)
- REST API integration
- Serverless execution pattern (Lambda-style)

## Running locally

```bash
pip install -r requirements.txt
python -m src.handler
