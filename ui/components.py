# ============================================================
# ui/components.py — Reusable UI Widget Components
# ============================================================
# Every small widget used by the main window lives here.
# This keeps main_window.py clean and focused on layout.
# ============================================================

from PyQt5.QtWidgets import (
    QFrame,         # Base class for card panels
    QLabel,         # Text / emoji labels
    QVBoxLayout,    # Vertical stacking layout
    QHBoxLayout,    # Horizontal stacking layout
)
from PyQt5.QtCore import Qt           # Alignment constants


# -----------------------------------------------------------
# StatCard — a small tile showing one weather metric
# -----------------------------------------------------------
class StatCard(QFrame):
    """
    A glassmorphism-style card that displays:
        ┌──────────────┐
        │  TITLE       │  ← small grey label (e.g. "HUMIDITY")
        │  value       │  ← large white label (e.g. "72%")
        └──────────────┘

    Parameters
    ----------
    title : str   — uppercase metric name shown in small text
    value : str   — the metric value shown in large text
    """

    def __init__(self, title: str, value: str, parent=None):
        super().__init__(parent)

        # Mark this frame so the QSS rule for #statCard applies
        self.setObjectName("statCard")

        # ── Layout: stack title above value ─────────────────
        layout = QVBoxLayout(self)
        layout.setContentsMargins(18, 14, 18, 14)
        layout.setSpacing(4)

        # Title label (e.g. "HUMIDITY")
        self.title_lbl = QLabel(title.upper())
        self.title_lbl.setObjectName("statTitle")
        self.title_lbl.setAlignment(Qt.AlignCenter)

        # Value label (e.g. "72%")
        self.value_lbl = QLabel(value)
        self.value_lbl.setObjectName("statValue")
        self.value_lbl.setAlignment(Qt.AlignCenter)

        layout.addWidget(self.title_lbl)
        layout.addWidget(self.value_lbl)

    # ── Public method to update the value at runtime ────────
    def set_value(self, value: str) -> None:
        """Update the metric value displayed on the card."""
        self.value_lbl.setText(value)


# -----------------------------------------------------------
# Divider — a thin horizontal or vertical line separator
# -----------------------------------------------------------
class Divider(QFrame):
    """
    A thin semi-transparent line used to visually separate
    sections inside the weather card.

    Parameters
    ----------
    orientation : Qt.Horizontal | Qt.Vertical  (default: Horizontal)
    """

    def __init__(self, orientation=Qt.Horizontal, parent=None):
        super().__init__(parent)

        if orientation == Qt.Horizontal:
            self.setFrameShape(QFrame.HLine)
        else:
            self.setFrameShape(QFrame.VLine)

        self.setFrameShadow(QFrame.Plain)
        # Inline style for the divider colour (QSS * rule can't
        # easily target QFrame shapes, so we use setStyleSheet)
        self.setStyleSheet("color: rgba(255,255,255,0.15);")
        self.setFixedHeight(1) if orientation == Qt.Horizontal else None
