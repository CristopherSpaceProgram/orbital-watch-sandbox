import json
import requests
from pathlib import Path

def fetch_neo_data(date: str, api_key: str = "DEMO_KEY") -> dict:
    params = {'start_date':date, 'end_date': date, "api_key": api_key}
    url = 'https://api.nasa.gov/neo/rest/v1/feed'
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()
    return data

def extract_asteroids(raw_data: dict, date: str) -> list[dict]:
    cleaned = []
    asteroids = raw_data["near_earth_objects"].get(date, [])
    for asteroid in asteroids:
        approach_data = asteroid.get("close_approach_data", [])
        if not approach_data:
            continue
        try:
            velocity = float(approach_data[0]["relative_velocity"]["kilometers_per_second"])
            distance = float(approach_data[0]["miss_distance"]["kilometers"])
        except (ValueError, TypeError):
            continue
        neo_clean = {"name": asteroid['name'],
                     "hazardous": asteroid["is_potentially_hazardous_asteroid"],
                     "max_diameter_m": round(asteroid["estimated_diameter"]["meters"]["estimated_diameter_max"],2),
                     "velocity_kms": round(velocity, 2),
                     "miss_distance_km": round(distance, 2)}
        cleaned.append(neo_clean)
    return cleaned

if __name__ == "__main__":
    target_date = "2026-12-18"
    output_path = Path("neo_clean.json")
    raw_data = fetch_neo_data(target_date)
    asteroids = extract_asteroids(raw_data, target_date)

    with open(output_path, 'w', encoding='utf-8') as file:
        json.dump(asteroids, file, indent=2)

    print(f"Quantity: {len(asteroids)}")

    hazardous_asteroids = []
    for hazard_asteroid in asteroids:
        if hazard_asteroid["hazardous"]:
            hazardous_asteroids.append(hazard_asteroid["name"])

    if hazardous_asteroids:
        print(f"Hazardous asteroids: {', '.join(hazardous_asteroids)}")
    else:
        print("None")
