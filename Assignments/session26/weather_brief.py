import csv
import os

import requests

API_HOST = "https://api.open-meteo.com/v1/forecast"


def fetch_forecast(lat, lon):
    params = {
        "latitude": lat,
        "longitude": lon,
        "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum",
        "forecast_days": 7,
        "timezone": "Asia/Kolkata",
    }
    try:
        res = requests.get(API_HOST, params=params, timeout=10)
        res.raise_for_status()
        return res.json()
    except requests.exceptions.RequestException as error:
        print(f"Error fetching forecast: {error}")
        return None


def analyze_forecast(file_path):
    with open(file_path, "r", encoding="utf-8", newline="") as csv_file:
        rows = list(csv.DictReader(csv_file))

    hottest_row = max(rows, key=lambda r: float(r["temp_max_c"]))

    totals = {}
    for row in rows:
        name = row["city"]
        totals[name] = totals.get(name, 0.0) + float(row["rain_mm"])

    rainiest_city = max(totals, key=totals.get)

    print(
        f"Hottest city-day: {hottest_row['city']} - {hottest_row['date']} "
        f"({hottest_row['temp_max_c']} C)"
    )
    print(f"City with most total rain: {rainiest_city} ({totals[rainiest_city]:.2f} mm)")


if __name__ == "__main__":
    csv_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gujarat_forecast.csv")
    analyze_forecast(csv_path)

    print("\n[Test 1] Valid call for Bhuj (23.25, 69.67)")
    bhuj = fetch_forecast(23.25, 69.67)
    if bhuj:
        print("Bhuj forecast days fetched:", len(bhuj["daily"]["time"]))

    print("\n[Test 2] Unreachable host")
    original_host = API_HOST
    API_HOST = "https://no-such-host.invalid/v1/forecast"
    failed = fetch_forecast(23.25, 69.67)
    API_HOST = original_host
    print("Unreachable host returned:", failed)
