# ============================================================
# services/weather_service.py — Weather API Layer
# ============================================================
# This module handles ALL communication with the OpenWeatherMap
# API.  The rest of the app never calls 'requests' directly;
# it always goes through the functions defined here.
# ============================================================

import requests                     # HTTP library for making API calls
from config import (                # Pull in our central settings
    API_KEY,
    BASE_URL,
    UNITS,
    REQUEST_TIMEOUT,
)


# -----------------------------------------------------------
# Custom Exception
# -----------------------------------------------------------
class WeatherServiceError(Exception):
    """
    Raised whenever the weather fetch fails for any reason
    (invalid city, no internet, bad API key, etc.).
    Catching this single exception type in the UI layer is
    enough to handle all API-related problems gracefully.
    """
    pass


# -----------------------------------------------------------
# Main fetch function
# -----------------------------------------------------------
def fetch_weather(city: str) -> dict:
    """
    Fetch current weather data for *city* from OpenWeatherMap.

    Parameters
    ----------
    city : str
        The city name typed by the user (e.g. "London").

    Returns
    -------
    dict
        A cleaned, flat dictionary that is easy for the UI to
        consume directly. Keys:
            city_name   – str  – display name from API
            country     – str  – 2-letter country code
            temp        – float – temperature in chosen unit
            feels_like  – float – "feels like" temperature
            humidity    – int   – relative humidity in %
            condition   – str  – human-readable description
            condition_main – str – main category (e.g. "Rain")
            wind_speed  – float – wind speed (m/s for metric)
            visibility  – int   – visibility in metres (or None)
            icon_code   – str  – OWM icon code (e.g. "10d")

    Raises
    ------
    WeatherServiceError
        On any failure: network error, 404 (city not found),
        401 (bad API key), or unexpected API response format.
    """

    # ---- Guard: empty input --------------------------------
    city = city.strip()
    if not city:
        raise WeatherServiceError("Please enter a city name.")

    # ---- Build the query parameters -------------------------
    params = {
        "q":       city,      # city name query
        "appid":   API_KEY,   # our API key
        "units":   UNITS,     # metric / imperial / standard
        "lang":    "en",      # English descriptions
    }

    # ---- Make the HTTP GET request --------------------------
    try:
        response = requests.get(
            BASE_URL,
            params=params,
            timeout=REQUEST_TIMEOUT,   # don't hang forever
        )
    except requests.exceptions.ConnectionError:
        raise WeatherServiceError(
            "No internet connection. Please check your network."
        )
    except requests.exceptions.Timeout:
        raise WeatherServiceError(
            "The request timed out. Please try again."
        )
    except requests.exceptions.RequestException as exc:
        # Catch-all for any other requests-related problem
        raise WeatherServiceError(f"Network error: {exc}")

    # ---- Interpret the HTTP status code ---------------------
    if response.status_code == 401:
        raise WeatherServiceError(
            "Invalid API key. Please check config.py and make sure "
            "your OpenWeatherMap key is correct and activated."
        )
    if response.status_code == 404:
        raise WeatherServiceError(
            f'City "{city}" not found. Please check the spelling '
            "and try again."
        )
    if response.status_code != 200:
        raise WeatherServiceError(
            f"Unexpected API response (HTTP {response.status_code}). "
            "Please try again later."
        )

    # ---- Parse the JSON payload -----------------------------
    try:
        raw = response.json()
    except ValueError:
        raise WeatherServiceError(
            "Received an unreadable response from the weather service."
        )

    # ---- Extract and return a clean data dictionary ---------
    try:
        data = {
            # Location info
            "city_name":      raw["name"],
            "country":        raw["sys"]["country"],

            # Temperature readings
            "temp":           raw["main"]["temp"],
            "feels_like":     raw["main"]["feels_like"],
            "temp_min":       raw["main"]["temp_min"],
            "temp_max":       raw["main"]["temp_max"],

            # Atmospheric conditions
            "humidity":       raw["main"]["humidity"],
            "pressure":       raw["main"]["pressure"],

            # Weather description (two levels of detail)
            "condition":      raw["weather"][0]["description"].title(),
            "condition_main": raw["weather"][0]["main"],   # e.g. "Rain"

            # Wind
            "wind_speed":     raw["wind"]["speed"],
            "wind_deg":       raw["wind"].get("deg", 0),

            # Visibility — not always present in the API response
            "visibility":     raw.get("visibility"),

            # Icon code for potential future use with OWM icons
            "icon_code":      raw["weather"][0]["icon"],
        }
    except (KeyError, IndexError) as exc:
        raise WeatherServiceError(
            f"Unexpected data format from API: missing field {exc}."
        )

    return data


# -----------------------------------------------------------
# Helper: Wind direction from degrees
# -----------------------------------------------------------
def degrees_to_compass(degrees: float) -> str:
    """
    Convert a wind-direction angle (0–360°) into a compass
    abbreviation like 'N', 'NE', 'SSW', etc.
    """
    directions = [
        "N", "NNE", "NE", "ENE",
        "E", "ESE", "SE", "SSE",
        "S", "SSW", "SW", "WSW",
        "W", "WNW", "NW", "NNW",
    ]
    # Each sector covers 360/16 = 22.5 degrees
    index = round(degrees / 22.5) % 16
    return directions[index]
