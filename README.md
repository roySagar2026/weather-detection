# 🌦️ WeatherLens — Desktop Weather Application

A modern, production-quality desktop weather app built with **Python + PyQt5**.
It fetches real-time weather data from OpenWeatherMap and displays it on a
dynamic background that changes with the weather condition.

---

## 📸 Preview

```
┌─────────────────────────────────────────────────────────┐
│  🔍  Search for a city…                       [ Search ] │
│                                                          │
│  ☀️                       │  Toronto                     │
│  43°                      │  CA                          │
│  Clear Sky                │  ┌──────────┐ ┌──────────┐  │
│                           │  │ HUMIDITY │ │FEELS LIKE│  │
│                           │  │   68%    │ │   45°C   │  │
│                           │  └──────────┘ └──────────┘  │
│                           │  ┌──────────┐ ┌──────────┐  │
│                           │  │   WIND   │ │VISIBILITY│  │
│                           │  │ 3.2 m/s  │ │  10 km   │  │
│                           │  └──────────┘ └──────────┘  │
└─────────────────────────────────────────────────────────┘
```

---

## ✅ Features

- 🔍 Search any city worldwide
- 🌡️ Live temperature, feels-like, humidity, wind, visibility
- 🎨 Glassmorphism UI with dynamic weather-based backgrounds
- ⚡ Non-blocking network calls (background thread)
- 🛡️ Graceful error handling (bad city, no internet, bad API key)
- 💨 Wind direction shown as compass bearing (N, NE, SSW…)

---

## 📁 Project Structure

```
weather_app/
├── main.py                  ← Run this to start the app
├── config.py                ← API key & all settings
├── download_assets.py       ← One-time image downloader
├── requirements.txt         ← Python dependencies
├── README.md                ← This file
│
├── services/
│   ├── __init__.py
│   └── weather_service.py   ← OpenWeatherMap API calls
│
├── ui/
│   ├── __init__.py
│   ├── main_window.py       ← Main PyQt5 window
│   ├── components.py        ← Reusable widgets (StatCard etc.)
│   └── styles.py            ← All QSS stylesheets
│
├── utils/
│   ├── __init__.py
│   └── helpers.py           ← Pure helper/utility functions
│
└── assets/
    └── images/
        ├── README.md        ← Image download instructions
        ├── clear.jpg
        ├── clouds.jpg
        ├── rain.jpg
        ├── snow.jpg
        ├── thunderstorm.jpg
        ├── mist.jpg
        └── default.jpg
```

---

## 🛠️ Complete Setup Guide (Step by Step)

Follow every step in order. Do not skip any.

---

### Step 1 — Install Python

Make sure Python 3.8 or newer is installed.

```bash
python --version
# Should print something like: Python 3.10.x
```

If Python is not installed, download it from https://www.python.org/downloads/
and install it.  During installation on Windows, **tick "Add Python to PATH"**.

---

### Step 2 — Download / Clone the Project

If you received a ZIP file, extract it.
If you are using Git:

```bash
git clone <your-repo-url>
cd weather_app
```

---

### Step 3 — Create a Virtual Environment

A virtual environment keeps the project's libraries isolated from your
system Python, preventing version conflicts.

**Windows (Command Prompt or PowerShell):**
```cmd
python -m venv venv
```

**macOS / Linux:**
```bash
python3 -m venv venv
```

You should now see a folder called `venv/` inside the project.

---

### Step 4 — Activate the Virtual Environment

You must activate the venv **every time** you open a new terminal session.

**Windows (Command Prompt):**
```cmd
venv\Scripts\activate.bat
```

**Windows (PowerShell):**
```powershell
venv\Scripts\Activate.ps1
```

> ⚠️ If PowerShell blocks scripts, run this once first:
> `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`

**macOS / Linux:**
```bash
source venv/bin/activate
```

When active, your terminal prompt will start with `(venv)`.

---

### Step 5 — Install Dependencies

With the virtual environment active, install all required libraries:

```bash
pip install -r requirements.txt
```

This installs:
- **PyQt5** — the desktop GUI framework
- **requests** — HTTP library for API calls

> 💡 On some Linux systems, PyQt5 also needs system packages:
> ```bash
> sudo apt-get install python3-pyqt5   # Ubuntu/Debian
> sudo dnf install python3-qt5         # Fedora
> ```

---

### Step 6 — Get a Free OpenWeatherMap API Key

1. Go to https://openweathermap.org/api
2. Click **"Sign Up"** (it's free)
3. After signing in, go to **"API Keys"** in your account dashboard
4. Copy the default key (or create a new one)
5. ⚠️ **New keys take up to 2 hours to activate** — wait before testing

---

### Step 7 — Add Your API Key to the Project

Open `config.py` in any text editor and replace the placeholder:

```python
# BEFORE:
API_KEY = "YOUR_API_KEY_HERE"

# AFTER (example):
API_KEY = "a1b2c3d4e5f6a1b2c3d4e5f6a1b2c3d4"
```

Save the file.

---

### Step 8 — Download Background Images

Run the asset downloader to fetch weather background images automatically:

```bash
python download_assets.py
```

This downloads 7 images (~3 MB total) into `assets/images/`.

> ⚠️ If your internet blocks Unsplash, follow the manual instructions
> in `assets/images/README.md`.

---

### Step 9 — Run the Application

```bash
python main.py
```

The WeatherLens window will open.
Type any city name (e.g. `London`, `Mumbai`, `New York`) and press
**Enter** or click **Search**.

---

## ⚙️ Configuration Options

All settings are in `config.py`.

| Setting              | Default   | Description                              |
|----------------------|-----------|------------------------------------------|
| `API_KEY`            | (yours)   | OpenWeatherMap API key                   |
| `UNITS`              | `"metric"`| `"metric"` °C · `"imperial"` °F          |
| `WINDOW_W / H`       | 900×600   | Default window size                      |
| `REQUEST_TIMEOUT`    | 10        | Seconds before network timeout           |
| `WEATHER_BACKGROUNDS`| (dict)    | Maps weather condition → image file      |
| `WEATHER_ICONS`      | (dict)    | Maps weather condition → emoji           |

---

## 🐛 Common Issues & Fixes

| Problem                              | Solution                                         |
|--------------------------------------|--------------------------------------------------|
| `ModuleNotFoundError: PyQt5`         | Run `pip install -r requirements.txt`            |
| `City not found`                     | Check spelling; try English city name            |
| `Invalid API key`                    | Double-check `config.py`; wait 2h after signup  |
| `No internet connection`             | Check network; firewall may block the API        |
| Background is plain dark blue        | Run `python download_assets.py`                  |
| App won't start on Linux             | Install `python3-pyqt5` via your package manager |
| PowerShell blocks `Activate.ps1`     | Run `Set-ExecutionPolicy RemoteSigned -Scope CurrentUser` |

---

## 📦 Dependencies

| Library    | Version  | Purpose                       |
|------------|----------|-------------------------------|
| PyQt5      | ≥ 5.15   | Desktop GUI framework         |
| requests   | ≥ 2.28   | HTTP requests to the API      |

---

## 📄 License

This project is provided for educational and personal use.
Background images are from Unsplash (free-to-use licence).
Weather data is from OpenWeatherMap (free tier).
