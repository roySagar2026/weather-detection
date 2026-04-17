# ============================================================
# utils/helpers.py — Utility / Helper Functions
# ============================================================
# Pure helper functions with NO side effects.
# They do not touch the UI or make network calls.
# ============================================================

import os                           # For path operations
from config import (
    WEATHER_BACKGROUNDS,
    WEATHER_ICONS,
    UNITS,
)


# -----------------------------------------------------------
# Background-image resolver
# -----------------------------------------------------------
def get_background_path(condition_main: str) -> str:
    """
    Return the absolute file path to the background image that
    matches the given weather condition.

    Parameters
    ----------
    condition_main : str
        The "main" weather category from the API, e.g. "Rain".

    Returns
    -------
    str
        Absolute path to the image file inside assets/images/.
        Falls back to "default.jpg" if no match is found.
    """
    # Normalise to lowercase so matching is case-insensitive
    key = condition_main.lower()

    # Look up the filename; fall back to "default" key
    filename = WEATHER_BACKGROUNDS.get(key, WEATHER_BACKGROUNDS["default"])

    # Build an absolute path relative to THIS file's location
    # → weather_app/assets/images/<filename>
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    image_path = os.path.join(base_dir, "assets", "images", filename)

    # If the specific image is missing on disk, try the default
    if not os.path.isfile(image_path):
        default_file = WEATHER_BACKGROUNDS["default"]
        fallback = os.path.join(base_dir, "assets", "images", default_file)
        return fallback if os.path.isfile(fallback) else ""

    return image_path


# -----------------------------------------------------------
# Weather emoji resolver
# -----------------------------------------------------------
def get_weather_icon(condition_main: str) -> str:
    """
    Return the emoji icon string for a given weather condition.

    Parameters
    ----------
    condition_main : str
        The "main" weather category from the API (e.g. "Snow").

    Returns
    -------
    str  — an emoji character like "❄️"
    """
    key = condition_main.lower()
    return WEATHER_ICONS.get(key, WEATHER_ICONS["default"])


# -----------------------------------------------------------
# Temperature formatter
# -----------------------------------------------------------
def format_temperature(temp: float) -> str:
    """
    Round and format a temperature value with the correct unit
    symbol based on the configured UNITS setting.

    Examples
    --------
    format_temperature(23.7)  →  "24°C"   (metric)
    format_temperature(74.6)  →  "75°F"   (imperial)
    format_temperature(296)   →  "296 K"  (standard)
    """
    unit_symbol = {
        "metric":   "°C",
        "imperial": "°F",
        "standard": " K",
    }.get(UNITS, "°C")

    return f"{round(temp)}{unit_symbol}"


# -----------------------------------------------------------
# Visibility formatter
# -----------------------------------------------------------
def format_visibility(metres) -> str:
    """
    Convert raw visibility in metres to a human-friendly string.

    Parameters
    ----------
    metres : int | None
        Visibility in metres as returned by the API, or None if
        the field was absent.

    Returns
    -------
    str  — e.g. "10 km", "800 m", or "N/A"
    """
    if metres is None:
        return "N/A"
    if metres >= 1000:
        return f"{metres / 1000:.1f} km"
    return f"{metres} m"


# -----------------------------------------------------------
# Wind speed formatter
# -----------------------------------------------------------
def format_wind(speed: float, direction: str = "") -> str:
    """
    Format wind speed with its unit and optionally a direction.

    Parameters
    ----------
    speed     : float — wind speed in the configured unit
    direction : str   — compass abbreviation (optional)

    Returns
    -------
    str — e.g. "12 m/s NW" or "7.2 m/s"
    """
    unit = "m/s" if UNITS in ("metric", "standard") else "mph"
    base = f"{speed:.1f} {unit}"
    return f"{base} {direction}".strip() if direction else base
