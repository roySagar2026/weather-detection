# ============================================================
# main.py — Application Entry Point
# ============================================================
# Run this file to launch WeatherLens:
#     python main.py
#
# This file does ONLY three things:
#   1. Create the QApplication instance
#   2. Create and show the main window
#   3. Hand control to Qt's event loop
# ============================================================

import sys                              # Needed for sys.argv and sys.exit
from PyQt5.QtWidgets import QApplication
from PyQt5.QtGui import QIcon
from PyQt5.QtCore import Qt

# Internal import — the main window class
from ui.main_window import WeatherApp


def main():
    """
    Bootstrap and run the WeatherLens desktop application.
    """

    # ── Enable high-DPI scaling (looks sharper on 4K/Retina) ─
    QApplication.setAttribute(Qt.AA_EnableHighDpiScaling, True)
    QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps, True)

    # ── Create the Qt application object ─────────────────────
    # sys.argv lets Qt handle any command-line arguments it
    # recognises (e.g. --display on Linux).
    app = QApplication(sys.argv)
    app.setApplicationName("WeatherLens")
    app.setApplicationVersion("1.0.0")
    app.setOrganizationName("WeatherLens")

    # ── Create and display the main window ───────────────────
    window = WeatherApp()
    window.show()

    # ── Enter Qt's event loop ─────────────────────────────────
    # exec_() blocks here until the user closes the window.
    # sys.exit() passes Qt's return code back to the OS.
    sys.exit(app.exec_())


# ── Standard Python entry-point guard ────────────────────────
# Ensures main() is only called when the script is run directly,
# not when it is imported as a module.
if __name__ == "__main__":
    main()
