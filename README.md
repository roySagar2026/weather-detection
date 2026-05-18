<div align="center">

# 🌦️ WeatherLens

### Modern Desktop Weather Application built with Python & PyQt5

<img src="https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/PyQt5-GUI-41CD52?style=for-the-badge&logo=qt&logoColor=white" />
<img src="https://img.shields.io/badge/OpenWeatherMap-API-orange?style=for-the-badge" />
<img src="https://img.shields.io/badge/Status-Active-success?style=for-the-badge" />

<br/>

A clean, modern, production-quality desktop weather application featuring  
real-time weather updates, dynamic backgrounds, and glassmorphism-inspired UI.

</div>

---

# ✨ Features

<table>
<tr>
<td width="50%">

### 🌍 Weather Features
- 🔍 Search any city worldwide
- 🌡️ Real-time temperature updates
- 💧 Humidity information
- 💨 Wind speed & direction
- 👁️ Visibility details
- 🌡️ Feels-like temperature

</td>

<td width="50%">

### 🎨 UI & Performance
- 🎨 Dynamic weather backgrounds
- ✨ Glassmorphism-inspired interface
- ⚡ Responsive & smooth UI
- 🛡️ Graceful error handling
- 🧩 Modular project structure
- 🚀 Background threaded API calls

</td>
</tr>
</table>

---

# 📸 Preview

<div align="center">

```text
┌───────────────────────────────────────────────────────────────┐
│ 🔍 Search for a city...                           [ Search ] │
│                                                               │
│ ☀️                        Toronto                             │
│ 43°C                      CA                                  │
│ Clear Sky                                                    │
│                                                               │
│ ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌────────────┐        │
│ │ HUMIDITY │ │ FEELS LK │ │   WIND   │ │ VISIBILITY │        │
│ │   68%    │ │   45°C   │ │  3.2m/s  │ │    10km    │        │
│ └──────────┘ └──────────┘ └──────────┘ └────────────┘        │
└───────────────────────────────────────────────────────────────┘
```

</div>

---

# 🗂️ Project Structure

```bash
weather_app/
│
├── main.py
├── config.py
├── download_assets.py
├── requirements.txt
├── README.md
│
├── services/
│   ├── __init__.py
│   └── weather_service.py
│
├── ui/
│   ├── __init__.py
│   ├── main_window.py
│   ├── components.py
│   └── styles.py
│
├── utils/
│   ├── __init__.py
│   └── helpers.py
│
└── assets/
    └── images/
        ├── clear.jpg
        ├── clouds.jpg
        ├── rain.jpg
        ├── snow.jpg
        ├── thunderstorm.jpg
        ├── mist.jpg
        └── default.jpg
```

---

# 🚀 Setup Guide

## 1️⃣ Clone Repository

```bash
git clone <your-repo-url>
cd weather_app
```

---

## 2️⃣ Create Virtual Environment

### 🪟 Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### 🍎 Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4️⃣ Get OpenWeatherMap API Key

1. Visit https://openweathermap.org/api
2. Create a free account
3. Generate your API key
4. Copy the key

---

## 5️⃣ Add API Key

Open `config.py`

```python
API_KEY = "YOUR_API_KEY"
```

---

## 6️⃣ Download Weather Assets

```bash
python download_assets.py
```

---

## 7️⃣ Run Application

```bash
python main.py
```

---

# ⚙️ Configuration

All application settings are available inside `config.py`.

| Setting | Description |
|----------|-------------|
| `API_KEY` | OpenWeatherMap API key |
| `UNITS` | metric / imperial |
| `WINDOW_W` | Window width |
| `WINDOW_H` | Window height |
| `REQUEST_TIMEOUT` | API timeout |
| `WEATHER_BACKGROUNDS` | Weather background mapping |
| `WEATHER_ICONS` | Weather icon mapping |

---

# 📦 Dependencies

<div align="center">

| Library | Purpose |
|----------|----------|
| **PyQt5** | GUI Framework |
| **requests** | API Communication |

</div>

---

# 🐛 Common Issues

| Problem | Solution |
|----------|----------|
| `ModuleNotFoundError: PyQt5` | Install dependencies using `pip install -r requirements.txt` |
| `Invalid API Key` | Verify API key in `config.py` |
| `City not found` | Check city spelling |
| Background not showing | Run `python download_assets.py` |
| No internet connection | Check network/firewall |

---

# 🌟 Future Improvements

- 🌍 7-Day Forecast
- 📍 Auto Location Detection
- 🌙 Dark / Light Theme
- 📊 Weather Charts
- 🔔 Weather Notifications
- 💾 Offline Weather Cache

---

# 📄 License

This project is intended for educational and personal use.

- Weather Data → OpenWeatherMap
- Background Images → Unsplash

---

<div align="center">

### ⭐ If you like this project, consider giving it a star!

Made with ❤️ using Python & PyQt5

</div>
