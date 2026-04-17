# ============================================================
# ui/main_window.py — Main Application Window
# ============================================================
# Contains WeatherApp (QMainWindow) — the single window that
# the user sees.  It wires together:
#   • the search bar
#   • the background image rendering
#   • the weather data display
#   • the network worker thread
# ============================================================

import os                               # Path operations
from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLineEdit, QPushButton, QLabel, QFrame,
    QGraphicsOpacityEffect, QSizePolicy, QScrollArea,
)
from PyQt5.QtCore import (
    Qt,             # Alignment / window flags
    QThread,        # Threading support
    pyqtSignal,     # Custom signals
    QTimer,         # For animation ticks
    QPropertyAnimation,  # Smooth value animation
    QEasingCurve,   # Easing functions for animations
    QSize,
)
from PyQt5.QtGui import (
    QPixmap,        # Holds images
    QPainter,       # Low-level drawing
    QColor,         # RGBA colour
    QLinearGradient,# Gradient helper
    QFont,          # Font object
    QIcon,
)

# Internal imports
from config import WINDOW_W, WINDOW_H, MIN_W, MIN_H, UNITS
from services.weather_service import fetch_weather, WeatherServiceError, degrees_to_compass
from utils.helpers import (
    get_background_path,
    get_weather_icon,
    format_temperature,
    format_visibility,
    format_wind,
)
from ui.styles import APP_STYLESHEET
from ui.components import StatCard, Divider


# ============================================================
# Worker Thread — keeps the UI responsive during API calls
# ============================================================
class WeatherWorker(QThread):
    """
    Runs fetch_weather() in a background thread so the UI
    never freezes while waiting for the network.

    Signals
    -------
    success(dict)  — emitted with weather data on success
    error(str)     — emitted with an error message on failure
    """

    success = pyqtSignal(dict)   # carries the weather dict
    error   = pyqtSignal(str)    # carries the error message

    def __init__(self, city: str):
        super().__init__()
        self.city = city         # city name to look up

    def run(self):
        """Called automatically when thread.start() is invoked."""
        try:
            data = fetch_weather(self.city)
            self.success.emit(data)          # send data to main thread
        except WeatherServiceError as exc:
            self.error.emit(str(exc))        # send error to main thread


# ============================================================
# Main Window
# ============================================================
class WeatherApp(QMainWindow):
    """
    The single top-level window of the application.

    Layout (top → bottom)
    ---------------------
    1. Search bar  (glassmorphism pill)
    2. Status / error label
    3. Weather card (glassmorphism panel)
       ├─ Left column : icon + temperature + condition
       └─ Right column: city, country, stat cards
    """

    def __init__(self):
        super().__init__()

        # ── Window meta ──────────────────────────────────────
        self.setWindowTitle("WeatherLens")
        self.setMinimumSize(MIN_W, MIN_H)
        self.resize(WINDOW_W, WINDOW_H)

        # ── Internal state ───────────────────────────────────
        self._bg_pixmap   = None      # Current background QPixmap
        self._overlay_opacity = 0.45  # Darkness of the dim overlay
        self._worker      = None      # WeatherWorker thread (kept alive)

        # ── Apply stylesheet ─────────────────────────────────
        self.setStyleSheet(APP_STYLESHEET)

        # ── Build UI ─────────────────────────────────────────
        self._build_ui()

        # ── Load default background ──────────────────────────
        self._set_background("")

    # ────────────────────────────────────────────────────────
    # UI Construction
    # ────────────────────────────────────────────────────────
    def _build_ui(self):
        """Create and arrange every widget in the window."""

        # Central widget (required by QMainWindow)
        central = QWidget()
        central.setObjectName("centralWidget")
        self.setCentralWidget(central)

        # Root vertical layout — everything stacks top-to-bottom
        root = QVBoxLayout(central)
        root.setContentsMargins(40, 30, 40, 30)
        root.setSpacing(16)

        # ── 1. Search bar ────────────────────────────────────
        root.addWidget(self._make_search_bar())

        # ── 2. Status / error message ────────────────────────
        self.status_lbl = QLabel("")
        self.status_lbl.setObjectName("statusLabel")
        self.status_lbl.setAlignment(Qt.AlignCenter)
        self.status_lbl.setWordWrap(True)
        root.addWidget(self.status_lbl)

        # ── 3. Weather card ──────────────────────────────────
        self.weather_card = self._make_weather_card()
        self.weather_card.setVisible(False)   # hidden until first search
        root.addWidget(self.weather_card, stretch=1)

        # ── 4. Push everything up (spacer at bottom) ─────────
        root.addStretch()

        # ── 5. Footer label ──────────────────────────────────
        footer = QLabel("Powered by OpenWeatherMap")
        footer.setAlignment(Qt.AlignCenter)
        footer.setStyleSheet("font-size:11px; color:rgba(255,255,255,0.40);")
        root.addWidget(footer)

    # ── Search bar ───────────────────────────────────────────
    def _make_search_bar(self) -> QFrame:
        """
        Build the pill-shaped glassmorphism search bar:
          [ 🔍  Type a city name...          Search ]
        """
        card = QFrame()
        card.setObjectName("searchCard")
        card.setFixedHeight(58)

        h = QHBoxLayout(card)
        h.setContentsMargins(20, 8, 10, 8)
        h.setSpacing(10)

        # Magnifying-glass emoji as a simple icon
        icon_lbl = QLabel("🔍")
        icon_lbl.setStyleSheet("font-size:18px; background:transparent;")
        h.addWidget(icon_lbl)

        # Text input
        self.search_input = QLineEdit()
        self.search_input.setObjectName("searchInput")
        self.search_input.setPlaceholderText("Search for a city…")
        self.search_input.setClearButtonEnabled(True)
        # Allow pressing Enter to trigger search
        self.search_input.returnPressed.connect(self._on_search)
        h.addWidget(self.search_input, stretch=1)

        # Search button
        self.search_btn = QPushButton("Search")
        self.search_btn.setObjectName("searchBtn")
        self.search_btn.setFixedHeight(40)
        self.search_btn.setCursor(Qt.PointingHandCursor)
        self.search_btn.clicked.connect(self._on_search)
        h.addWidget(self.search_btn)

        return card

    # ── Weather display card ─────────────────────────────────
    def _make_weather_card(self) -> QFrame:
        """
        Build the main glassmorphism weather information panel.

        ┌──────────────────────────────────────────┐
        │  [LEFT]           │  [RIGHT]             │
        │  icon (emoji)     │  City Name           │
        │  temperature      │  COUNTRY             │
        │  condition text   │  ──────────────────  │
        │                   │  [stat grid]         │
        └──────────────────────────────────────────┘
        """
        card = QFrame()
        card.setObjectName("weatherCard")

        # Outer horizontal layout — splits left & right columns
        outer = QHBoxLayout(card)
        outer.setContentsMargins(40, 30, 40, 30)
        outer.setSpacing(40)

        # ── LEFT column ──────────────────────────────────────
        left = QVBoxLayout()
        left.setSpacing(6)
        left.setAlignment(Qt.AlignCenter)

        # Weather emoji icon
        self.icon_lbl = QLabel("🌡️")
        self.icon_lbl.setObjectName("iconLabel")
        self.icon_lbl.setAlignment(Qt.AlignCenter)
        left.addWidget(self.icon_lbl)

        # Big temperature number
        self.temp_lbl = QLabel("--°")
        self.temp_lbl.setObjectName("tempLabel")
        self.temp_lbl.setAlignment(Qt.AlignCenter)
        left.addWidget(self.temp_lbl)

        # Weather condition text
        self.condition_lbl = QLabel("--")
        self.condition_lbl.setObjectName("conditionLabel")
        self.condition_lbl.setAlignment(Qt.AlignCenter)
        left.addWidget(self.condition_lbl)

        outer.addLayout(left, stretch=4)

        # ── Vertical divider ─────────────────────────────────
        vdiv = QFrame()
        vdiv.setFrameShape(QFrame.VLine)
        vdiv.setStyleSheet("color: rgba(255,255,255,0.20);")
        outer.addWidget(vdiv)

        # ── RIGHT column ─────────────────────────────────────
        right = QVBoxLayout()
        right.setSpacing(10)

        # City name
        self.city_lbl = QLabel("--")
        self.city_lbl.setObjectName("cityLabel")
        right.addWidget(self.city_lbl)

        # Country code
        self.country_lbl = QLabel("--")
        self.country_lbl.setObjectName("countryLabel")
        right.addWidget(self.country_lbl)

        # Thin horizontal divider
        right.addWidget(Divider())
        right.addSpacing(8)

        # Stat cards in a 2×2 grid (two rows of two)
        self.stat_humidity   = StatCard("Humidity",    "--")
        self.stat_feels      = StatCard("Feels Like",  "--")
        self.stat_wind       = StatCard("Wind",        "--")
        self.stat_visibility = StatCard("Visibility",  "--")

        row1 = QHBoxLayout()
        row1.setSpacing(12)
        row1.addWidget(self.stat_humidity)
        row1.addWidget(self.stat_feels)
        right.addLayout(row1)

        row2 = QHBoxLayout()
        row2.setSpacing(12)
        row2.addWidget(self.stat_wind)
        row2.addWidget(self.stat_visibility)
        right.addLayout(row2)

        right.addStretch()
        outer.addLayout(right, stretch=5)

        return card

    # ────────────────────────────────────────────────────────
    # Search Logic
    # ────────────────────────────────────────────────────────
    def _on_search(self):
        """
        Called when the user clicks Search or presses Enter.
        1. Validate input
        2. Show loading state
        3. Launch WeatherWorker in background thread
        """
        city = self.search_input.text().strip()
        if not city:
            self._show_status("⚠️  Please enter a city name.")
            return

        # Disable the button so the user can't spam-click
        self.search_btn.setEnabled(False)
        self.search_btn.setText("Loading…")
        self._show_status("")

        # Spin up the background worker thread
        self._worker = WeatherWorker(city)
        self._worker.success.connect(self._on_weather_success)
        self._worker.error.connect(self._on_weather_error)
        self._worker.finished.connect(self._on_worker_done)
        self._worker.start()

    def _on_worker_done(self):
        """Re-enable the search button after the worker finishes."""
        self.search_btn.setEnabled(True)
        self.search_btn.setText("Search")

    # ────────────────────────────────────────────────────────
    # Data Display
    # ────────────────────────────────────────────────────────
    def _on_weather_success(self, data: dict):
        """
        Receives the cleaned weather dict from WeatherWorker.
        Updates every label/card and swaps the background image.
        """
        cond_main = data["condition_main"]   # e.g. "Rain"

        # ── Update labels ────────────────────────────────────
        self.icon_lbl.setText(get_weather_icon(cond_main))
        self.temp_lbl.setText(format_temperature(data["temp"]))
        self.condition_lbl.setText(data["condition"])
        self.city_lbl.setText(data["city_name"])
        self.country_lbl.setText(data["country"])

        # ── Update stat cards ────────────────────────────────
        self.stat_humidity.set_value(f'{data["humidity"]}%')
        self.stat_feels.set_value(format_temperature(data["feels_like"]))
        compass = degrees_to_compass(data["wind_deg"])
        self.stat_wind.set_value(format_wind(data["wind_speed"], compass))
        self.stat_visibility.set_value(format_visibility(data["visibility"]))

        # ── Swap background image ────────────────────────────
        bg_path = get_background_path(cond_main)
        self._set_background(bg_path)

        # ── Show the card (hidden on first launch) ───────────
        self.weather_card.setVisible(True)
        self._show_status("")         # clear any previous error

        # ── Trigger a repaint so the new background renders ──
        self.update()

    def _on_weather_error(self, message: str):
        """Show the error message and hide the weather card."""
        self._show_status(f"❌  {message}")
        self.weather_card.setVisible(False)

    def _show_status(self, message: str):
        """Update the status label (shows errors or clears it)."""
        self.status_lbl.setText(message)

    # ────────────────────────────────────────────────────────
    # Background Image
    # ────────────────────────────────────────────────────────
    def _set_background(self, path: str):
        """
        Load an image from *path* into self._bg_pixmap.
        Falls back to a gradient if the file doesn't exist.
        """
        if path and os.path.isfile(path):
            self._bg_pixmap = QPixmap(path)
        else:
            # No image on disk → use None (gradient painted in paintEvent)
            self._bg_pixmap = None
        self.update()   # triggers paintEvent

    # ────────────────────────────────────────────────────────
    # Custom Background Painting
    # ────────────────────────────────────────────────────────
    def paintEvent(self, event):
        """
        Override paintEvent to draw:
          1. Background image (or gradient fallback)
          2. Semi-transparent dark overlay for text readability
        """
        painter = QPainter(self)
        painter.setRenderHint(QPainter.SmoothPixmapTransform)

        rect = self.rect()   # full window rectangle

        if self._bg_pixmap and not self._bg_pixmap.isNull():
            # Scale image to cover full window, preserving aspect ratio
            scaled = self._bg_pixmap.scaled(
                rect.size(),
                Qt.KeepAspectRatioByExpanding,
                Qt.SmoothTransformation,
            )
            # Centre the scaled image (it may be wider/taller than window)
            x = (rect.width()  - scaled.width())  // 2
            y = (rect.height() - scaled.height()) // 2
            painter.drawPixmap(x, y, scaled)
        else:
            # Fallback: a deep-blue-to-indigo gradient
            gradient = QLinearGradient(0, 0, 0, rect.height())
            gradient.setColorAt(0.0, QColor(15, 32, 80))
            gradient.setColorAt(1.0, QColor(0, 8, 30))
            painter.fillRect(rect, gradient)

        # Dark overlay — improves contrast for white text
        overlay = QColor(0, 0, 0, int(255 * self._overlay_opacity))
        painter.fillRect(rect, overlay)

        painter.end()

    # ────────────────────────────────────────────────────────
    # Keyboard Shortcut
    # ────────────────────────────────────────────────────────
    def keyPressEvent(self, event):
        """Allow Escape key to clear the search field."""
        if event.key() == Qt.Key_Escape:
            self.search_input.clear()
            self.search_input.setFocus()
        else:
            super().keyPressEvent(event)
