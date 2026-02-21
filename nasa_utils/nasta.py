import requests
import json
import os
from pprint import pprint
from time import ctime
from datetime import datetime
from typing import Any, Dict

def fetch_neo_data(api_key: str, date: str) -> Dict[str, Any]:
    """
    Fetches Near Earth Object (NEO) data from NASA API for a specific date.

    Args:
        api_key (str): The NASA API key.
        date (str): The date to fetch data for (YYYY-MM-DD).

    Returns:
        Dict[str, Any]: The JSON response from the API.
    """
    url = f'https://api.nasa.gov/neo/rest/v1/feed?start_date={date}&end_date={date}&api_key={api_key}'
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data: {e}")
        return {}

def process_asteroid(asteroid: Dict[str, Any]) -> None:
    """
    Prints detailed information about a single asteroid.

    Args:
        asteroid (Dict[str, Any]): The asteroid data dictionary.
    """
    print(f"Name: {asteroid.get('name')}")
    print(f"ID: {asteroid.get('id')}")
    print(f"NASA URL: {asteroid.get('nasa_jpl_url')}")
    print(f"Absolute Magnitude: {asteroid.get('absolute_magnitude_h')}")

    dia = asteroid.get('estimated_diameter', {})
    if dia:
        meters = dia.get('meters', {})
        avg_dia = (meters.get('estimated_diameter_min', 0) + meters.get('estimated_diameter_max', 0)) / 2
        print(f"Average Diameter (m): {avg_dia}")

    print(f"Potentially Hazardous: {asteroid.get('is_potentially_hazardous_asteroid')}")
    print(f"Sentry Object: {asteroid.get('is_sentry_object')}")

    close_data = asteroid.get('close_approach_data', [])
    if close_data:
        approach = close_data[0]
        date = approach.get('epoch_date_close_approach')
        if date:
            print(f"Epoch Date: {date}")
            print(f"Date: {ctime(date/1000)}")

        print(f"Miss Distance (km): {approach.get('miss_distance', {}).get('kilometers')}")
        print(f"Relative Velocity (km/h): {approach.get('relative_velocity', {}).get('kilometers_per_hour')}")

def main():
    """
    Main function to execute the script.
    """
    api_key = os.getenv('NASA_API_KEY')
    if not api_key:
        print("Error: NASA_API_KEY environment variable not set.")
        return

    current_date = datetime.now().strftime('%Y-%m-%d')
    print(f"Fetching data for {current_date}...")

    data = fetch_neo_data(api_key, current_date)

    if not data:
        return

    # Save to file
    file_path = "example.json"
    with open(file_path, 'w') as json_file:
        json.dump(data, json_file, indent=4)
    print(f"Data saved to {file_path}")

    neo = data.get('near_earth_objects', {})
    if current_date not in neo:
        print("No NEO data found for today.")
        return

    todays_neos = neo[current_date]
    print(f"Found {len(todays_neos)} Near Earth Objects today.")

    for near in todays_neos:
        print(f"{near['id']}, {near['name']}, {near['absolute_magnitude_h']}")

    if todays_neos:
        print("\n--- Detailed Info for First Asteroid ---")
        process_asteroid(todays_neos[0])

if __name__ == "__main__":
    main()
