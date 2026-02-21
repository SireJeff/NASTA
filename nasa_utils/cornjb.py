import requests
import json
import schedule
import time
import os
from pprint import pprint
from datetime import datetime, timedelta
from typing import Any, Dict

def get_neo_data():
    """
    Fetches Near Earth Object (NEO) data from NASA API for the current date.
    """
    api_key = os.getenv('NASA_API_KEY')
    if not api_key:
        print("Error: NASA_API_KEY environment variable not set.")
        return

    current_date = datetime.now().strftime('%Y-%m-%d')
    url = f'https://api.nasa.gov/neo/rest/v1/feed?start_date={current_date}&end_date={current_date}&api_key={api_key}'

    try:
        r = requests.get(url)
        r.raise_for_status()
        data = r.json()
        print(f"Fetched data for {current_date}")

        # Extracting asteroid data
        neo = data.get('near_earth_objects', {}).get(current_date, [])

        for near in neo:
            close_approach = near.get('close_approach_data', [{}])[0]
            approach_date = close_approach.get('close_approach_date_full', 'Unknown Date')
            print(f"{near['id']}, {near['name']}, {approach_date}")

    except requests.exceptions.RequestException as e:
        print(f"Error fetching data: {e}")

def main():
    """
    Main function to schedule the job.
    """
    # Define the job to be run in 1 minute from now (for logging purposes)
    start_time = datetime.now() + timedelta(minutes=1)
    start_hour = start_time.hour
    start_minute = start_time.minute

    job_time = f"{start_hour:02d}:{start_minute:02d}"
    print(f"Job scheduled to start checking. Next check logged at: {job_time}")

    # Schedule the job to run every 100 seconds
    schedule.every(100).seconds.do(get_neo_data)

    # Run the job continuously
    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()
