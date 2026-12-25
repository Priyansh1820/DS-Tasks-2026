import argparse
import csv
import time
from datetime import datetime
from pathlib import Path

import requests

BASE_DIR = Path(__file__).resolve().parent
API_URL = "https://air-quality-api.open-meteo.com/v1/air-quality"
HISTORY_FILE = BASE_DIR / "aqi_history.csv"
ERROR_LOG_FILE = BASE_DIR / "aqi_errors.log"

INTERVAL_SECONDS = 3600

CITIES = {
    "Ahmedabad": (23.03, 72.58),
    "Surat": (21.17, 72.83),
    "Vadodara": (22.31, 73.18),
    "Rajkot": (22.30, 70.80),
    "Mumbai": (19.08, 72.88),
    "Delhi": (28.61, 77.21),
    "Pune": (18.52, 73.86),
    "Bengaluru": (12.97, 77.59),
    "Chennai": (13.08, 80.27),
    "Kolkata": (22.57, 88.36),
}


def log_error(message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with ERROR_LOG_FILE.open("a", encoding="utf-8") as f:
        f.write(f"{timestamp} | {message}\n")


def fetch_city(lat, lon, retries=3, url=API_URL, hourly="pm2_5"):
    """Fetch 24 hourly PM2.5 readings for a location with retries and error logging."""
    params = {
        "latitude": lat,
        "longitude": lon,
        "hourly": hourly,
        "forecast_days": 1,
        "timezone": "Asia/Kolkata",
    }

    for attempt in range(retries):
        try:
            response = requests.get(url, params=params, timeout=10)
            if response.status_code == 429:
                msg = f"HTTP 429 for ({lat}, {lon}) attempt {attempt + 1}/{retries}"
                print(msg)
                log_error(msg)
                if attempt < retries - 1:
                    time.sleep(2 ** attempt)
                    continue
                return None

            if response.status_code != 200:
                msg = f"HTTP {response.status_code} for ({lat}, {lon}) hourly={hourly!r}: {response.text[:150]}"
                print(msg)
                log_error(msg)
                return None

            data = response.json()
            return data.get("hourly", {}).get(hourly, [])

        except requests.RequestException as exc:
            msg = f"RequestException for ({lat}, {lon}) url={url} attempt {attempt + 1}/{retries}: {exc}"
            print(msg)
            log_error(msg)
            if attempt < retries - 1:
                time.sleep(2 ** attempt)
                continue
            return None

    return None


def run_once():
    """Fetch current hour PM2.5 for all 10 cities and append to aqi_history.csv."""
    now = datetime.now()
    timestamp = now.strftime("%Y-%m-%d %H:%M:%S")
    hour_index = now.hour

    file_exists = HISTORY_FILE.exists() and HISTORY_FILE.stat().st_size > 0
    rows_written = 0

    with HISTORY_FILE.open("a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["timestamp", "city", "pm2_5"])

        for city, (lat, lon) in CITIES.items():
            values = fetch_city(lat, lon)
            pm2_5 = None
            if values and hour_index < len(values):
                pm2_5 = values[hour_index]
            writer.writerow([timestamp, city, pm2_5])
            rows_written += 1

    print(f"[{timestamp}] Appended {rows_written} rows (hour {hour_index}) to {HISTORY_FILE.name}.")
    return rows_written


def run_loop(interval_seconds=INTERVAL_SECONDS, rounds=None):
    """Run run_once() repeatedly every interval_seconds (optionally limited to rounds)."""
    completed = 0
    while rounds is None or completed < rounds:
        completed += 1
        print(f"--- Round {completed}" + (f"/{rounds}" if rounds is not None else "") + " ---")
        run_once()
        if rounds is None or completed < rounds:
            print(f"Sleeping {interval_seconds} seconds...")
            time.sleep(interval_seconds)


def test_errors():
    """Verify error logging with an invalid hourly variable (HTTP 400) and an unreachable host."""
    print("Testing error 1: invalid hourly variable ('not_a_variable')...")
    fetch_city(23.03, 72.58, retries=3, hourly="not_a_variable")

    print("Testing error 2: unreachable host...")
    fetch_city(23.03, 72.58, retries=3, url="https://unreachable.invalid.example/v1/air-quality")

    print(f"Error tests complete. Check {ERROR_LOG_FILE.name}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Hourly AQI data collector")
    parser.add_argument("--interval", type=int, default=INTERVAL_SECONDS, help="Seconds between rounds")
    parser.add_argument("--rounds", type=int, default=None, help="Number of rounds to run")
    parser.add_argument("--test-errors", action="store_true", help="Run error logging tests")
    args = parser.parse_args()

    if args.test_errors:
        test_errors()
    else:
        run_loop(interval_seconds=args.interval, rounds=args.rounds)
