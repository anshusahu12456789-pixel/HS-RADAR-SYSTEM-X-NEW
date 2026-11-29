
from PySide6.QtWidgets import (
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QLabel,
    QFrame
)

from PySide6.QtCore import Qt

from app.earth_renderer import EarthRenderer
from app.satellite_renderer import SatelliteRenderer
from app.aircraft_renderer import AircraftRenderer


class AerospaceScene(QWidget):

    def __init__(self, parent=None):
        super().__init__(parent)

        main_layout = QHBoxLayout(self)
        main_layout.setSpacing(10)

        # Earth panel
        earth_panel = self.create_panel(
            "PLANET EARTH",
            EarthRenderer()
        )

        # Satellite panel
        satellite_panel = self.create_panel(
            "ORBITAL SATELLITE",
            SatelliteRenderer()
        )

        # Aircraft panel
        aircraft_panel = self.create_panel(
            "FIGHTER AIRCRAFT",
            AircraftRenderer()
        )

        main_layout.addWidget(earth_panel)
        main_layout.addWidget(satellite_panel)
        main_layout.addWidget(aircraft_panel)

    def create_panel(self, title, display):

        panel = QFrame()
        panel.setStyleSheet("""
            QFrame {
                background-color: #06130b;
                border: 1px solid #168b35;
                border-radius: 8px;
            }
        """)

        layout = QVBoxLayout(panel)

        heading = QLabel(title)
        heading.setAlignment(Qt.AlignCenter)

        heading.setStyleSheet("""
            color: #39ff14;
            font-size: 13px;
            font-weight: bold;
            padding: 6px;
        """)

        layout.addWidget(heading)
        layout.addWidget(display, 1)

        return panel
      
