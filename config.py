# ============================================================
# config.py — Central Configuration File
# ============================================================
# All API keys, URLs, and app-level settings live here.
# If you need to change the API key or tweak defaults,
# this is the ONLY file you need to edit.
# ============================================================

# -----------------------------------------------------------
# OpenWeatherMap API Configuration
# -----------------------------------------------------------
# Sign up for a free key at: https://openweathermap.org/api
# Paste your key below (replace the placeholder string).
API_KEY = "YOUR_API_KEY_HERE"

# Base URL for the "Current Weather" endpoint (v2.5)
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

# Temperature unit: "metric" → °C | "imperial" → °F | "standard" → K
UNITS = "metric"

# -----------------------------------------------------------
# Application Window Settings
# -----------------------------------------------------------
APP_TITLE  = "WeatherLens"   # Title shown in the title-bar
WINDOW_W   = 900             # Default window width  (pixels)
WINDOW_H   = 600             # Default window height (pixels)
MIN_W      = 800             # Minimum allowed width
MIN_H      = 550             # Minimum allowed height

# -----------------------------------------------------------
# Request / Network Settings
# -----------------------------------------------------------
# How many seconds to wait before giving up on a network call
REQUEST_TIMEOUT = 10

# -----------------------------------------------------------
# Weather-condition → background-image mapping
# -----------------------------------------------------------
# Keys must match the "main" field returned by the API
# (case-insensitive comparison is done in weather_service.py).
# Values are filenames inside  assets/images/.
WEATHER_BACKGROUNDS = {
    "clear":        "clear.jpg",
    "clouds":       "clouds.jpg",
    "rain":         "rain.jpg",
    "drizzle":      "rain.jpg",      # drizzle reuses the rain image
    "thunderstorm": "thunderstorm.jpg",
    "snow":         "snow.jpg",
    "mist":         "mist.jpg",
    "fog":          "mist.jpg",      # fog reuses the mist image
    "haze":         "mist.jpg",
    "smoke":        "mist.jpg",
    "dust":         "mist.jpg",
    "sand":         "mist.jpg",
    "ash":          "mist.jpg",
    "squall":       "rain.jpg",
    "tornado":      "thunderstorm.jpg",
    "default":      "default.jpg",   # fallback when condition not listed
}

# -----------------------------------------------------------
# Weather-condition → emoji icon mapping
# -----------------------------------------------------------
# Used in the UI to display a quick visual indicator
# without needing an external icon library.
WEATHER_ICONS = {
    "clear":        "☀️",
    "clouds":       "☁️",
    "rain":         "🌧️",
    "drizzle":      "🌦️",
    "thunderstorm": "⛈️",
    "snow":         "❄️",
    "mist":         "🌫️",
    "fog":          "🌫️",
    "haze":         "🌫️",
    "smoke":        "🌫️",
    "dust":         "🌪️",
    "sand":         "🌪️",
    "ash":          "🌋",
    "squall":       "💨",
    "tornado":      "🌪️",
    "default":      "🌡️",
}
