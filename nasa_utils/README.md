# NASA API Utilities

This directory contains Python scripts for interacting with the NASA Near Earth Object (NEO) API.

## Scripts

### `nasta.py`
A script that fetches NEO data for the current date, saves it to `example.json`, and prints detailed information about the first asteroid found.

**Usage:**
```bash
python nasta.py
```

### `cornjb.py`
A scheduled job that runs continuously and fetches NEO data every 100 seconds (configurable).

**Usage:**
```bash
python cornjb.py
```

## Configuration

You need a NASA API key to run these scripts. Get one at [https://api.nasa.gov/](https://api.nasa.gov/).

Set the environment variable before running:
```bash
export NASA_API_KEY='your_api_key_here'
```

Or use a `.env` file in the root directory (see root README).

## Docker

Build and run using Docker:
```bash
docker build -t nasa-utils .
docker run -e NASA_API_KEY='your_key' nasa-utils
```
