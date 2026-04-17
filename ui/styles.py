# ============================================================
# ui/styles.py — All Qt Style Sheets (QSS) in one place
# ============================================================
# Keeping every style string here means the main window code
# stays clean.  QSS is CSS-like syntax understood by PyQt5.
# ============================================================


# -----------------------------------------------------------
# Main application stylesheet
# -----------------------------------------------------------
# Applied once to QApplication so it cascades everywhere.
APP_STYLESHEET = """
/* ── Global font reset ──────────────────────────────────── */
* {
    font-family: 'Segoe UI', 'SF Pro Display', 'Helvetica Neue',
                 Arial, sans-serif;
    color: white;
    border: none;
    outline: none;
}

/* ── Main window background (painted via paintEvent) ────── */
QMainWindow {
    background: transparent;
}

/* ── Central widget (transparent so background shows) ───── */
QWidget#centralWidget {
    background: transparent;
}

/* ── Search bar wrapper (glassmorphism card) ────────────── */
QFrame#searchCard {
    background: rgba(255, 255, 255, 0.15);
    border: 1px solid rgba(255, 255, 255, 0.3);
    border-radius: 50px;
}

/* ── Text input inside the search bar ───────────────────── */
QLineEdit#searchInput {
    background: transparent;
    color: white;
    font-size: 16px;
    font-weight: 400;
    padding: 0px 10px;
    border: none;
}
QLineEdit#searchInput::placeholder {
    color: rgba(255, 255, 255, 0.55);
}

/* ── Search / Go button ──────────────────────────────────── */
QPushButton#searchBtn {
    background: rgba(255, 255, 255, 0.25);
    color: white;
    font-size: 15px;
    font-weight: 600;
    border-radius: 40px;
    padding: 8px 22px;
}
QPushButton#searchBtn:hover {
    background: rgba(255, 255, 255, 0.40);
}
QPushButton#searchBtn:pressed {
    background: rgba(255, 255, 255, 0.55);
}

/* ── Weather data card (glassmorphism panel) ────────────── */
QFrame#weatherCard {
    background: rgba(0, 0, 0, 0.30);
    border: 1px solid rgba(255, 255, 255, 0.18);
    border-radius: 28px;
}

/* ── City name label ─────────────────────────────────────── */
QLabel#cityLabel {
    font-size: 36px;
    font-weight: 700;
    color: white;
    letter-spacing: 1px;
}

/* ── Country / sub-title ─────────────────────────────────── */
QLabel#countryLabel {
    font-size: 16px;
    font-weight: 400;
    color: rgba(255, 255, 255, 0.75);
    letter-spacing: 2px;
}

/* ── Big temperature number ──────────────────────────────── */
QLabel#tempLabel {
    font-size: 90px;
    font-weight: 200;    /* ultra-light gives premium look    */
    color: white;
    letter-spacing: -4px;
}

/* ── Weather condition description ──────────────────────── */
QLabel#conditionLabel {
    font-size: 20px;
    font-weight: 400;
    color: rgba(255, 255, 255, 0.90);
}

/* ── Emoji weather icon ──────────────────────────────────── */
QLabel#iconLabel {
    font-size: 72px;
}

/* ── Stat cards (humidity, feels like, wind, visibility) ── */
QFrame#statCard {
    background: rgba(255, 255, 255, 0.12);
    border: 1px solid rgba(255, 255, 255, 0.20);
    border-radius: 18px;
}
QLabel#statTitle {
    font-size: 11px;
    font-weight: 600;
    color: rgba(255, 255, 255, 0.60);
    letter-spacing: 1.5px;
}
QLabel#statValue {
    font-size: 20px;
    font-weight: 600;
    color: white;
}

/* ── Error / status message ──────────────────────────────── */
QLabel#statusLabel {
    font-size: 14px;
    color: rgba(255, 200, 150, 0.90);
}

/* ── Loading spinner label ───────────────────────────────── */
QLabel#loadingLabel {
    font-size: 16px;
    color: rgba(255, 255, 255, 0.80);
    letter-spacing: 2px;
}
"""
