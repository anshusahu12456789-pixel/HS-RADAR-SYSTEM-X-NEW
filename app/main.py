
import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QVBoxLayout, QLabel, QHBoxLayout,
    QPushButton, QFrame
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont


class RadarSystem(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("HS RADAR SYSTEM X")
        self.resize(1400, 850)

        self.setStyleSheet("""
            QMainWindow, QWidget {
                background-color: #050B0A;
                color: #39FF70;
            }
            QLabel {
                color: #39FF70;
            }
            QPushButton {
                background-color: #10251A;
                color: #39FF70;
                border: 1px solid #20D65A;
                border-radius: 9px;
                padding: 13px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #176A35;
            }
        """)

        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)

        title = QLabel("HS RADAR SYSTEM X")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setFont(QFont("Arial", 25, QFont.Weight.Bold))
        layout.addWidget(title)

        self.connection = QLabel("● OFFLINE | HC-05 SPP")
        self.connection.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.connection.setStyleSheet("color: #FF4040;")
        layout.addWidget(self.connection)

        panels = QHBoxLayout()

        for name in [
            "EARTH & SATELLITE",
            "LIVE RADAR DETECTION",
            "AIRCRAFT MONITOR"
        ]:
            panel = QFrame()
            panel.setStyleSheet("""
                QFrame {
                    background: #091710;
                    border: 1px solid #168B48;
                    border-radius: 12px;
                }
            """)

            panel_layout = QVBoxLayout(panel)
            label = QLabel(name)
            label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            label.setFont(QFont("Arial", 13, QFont.Weight.Bold))
            panel_layout.addWidget(label)

            panels.addWidget(panel)

        layout.addLayout(panels, 5)

        controls = QHBoxLayout()

        for name in [
            "LEFT", "CENTER", "RIGHT",
            "AUTO SCAN", "MANUAL", "STOP"
        ]:
            button = QPushButton(name)
            controls.addWidget(button)

        layout.addLayout(controls)

        log = QLabel("COMMAND LOG | TX / RX")
        layout.addWidget(log)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = RadarSystem()
    window.show()
    sys.exit(app.exec())
      
