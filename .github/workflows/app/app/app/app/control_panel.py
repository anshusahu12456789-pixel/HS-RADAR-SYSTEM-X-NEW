
from PySide6.QtWidgets import (
    QWidget, QGridLayout, QPushButton,
    QVBoxLayout, QLabel
)
from PySide6.QtCore import Signal, Qt


class ControlPanel(QWidget):

    command_requested = Signal(str)

    def __init__(self, parent=None):
        super().__init__(parent)

        layout = QVBoxLayout(self)

        heading = QLabel("SYSTEM CONTROL")
        heading.setAlignment(Qt.AlignmentFlag.AlignCenter)
        heading.setStyleSheet(
            "color: #39FF70; font-size: 18px; font-weight: bold;"
        )
        layout.addWidget(heading)

        grid = QGridLayout()
        layout.addLayout(grid)

        controls = [
            ("SERVO LEFT", "SERVO_LEFT", "#087E9B"),
            ("SERVO CENTRE", "SERVO_CENTER", "#7543B5"),
            ("SERVO RIGHT", "SERVO_RIGHT", "#1766B5"),
            ("AUTO SCAN", "AUTO", "#087A39"),
            ("MANUAL", "MANUAL", "#B56A13"),
            ("STOP", "STOP", "#B52D35"),
            ("GREEN LED ON", "GREEN_ON", "#087A39"),
            ("GREEN LED OFF", "GREEN_OFF", "#394C43"),
            ("YELLOW LED ON", "YELLOW_ON", "#B58A00"),
            ("YELLOW LED OFF", "YELLOW_OFF", "#665B28"),
            ("RED LED ON", "RED_ON", "#B52D35"),
            ("RED LED OFF", "RED_OFF", "#594044"),
            ("BUZZER ON", "BUZZER_ON", "#087E9B"),
            ("BUZZER OFF", "BUZZER_OFF", "#394C59"),
        ]

        for index, (label, command, color) in enumerate(controls):
            button = QPushButton(label)

            button.setMinimumHeight(43)
            button.setStyleSheet(f"""
                QPushButton {{
                    background-color: {color};
                    color: white;
                    border: 1px solid #39FF70;
                    border-radius: 8px;
                    font-weight: bold;
                    padding: 8px;
                }}
                QPushButton:hover {{
                    border: 2px solid white;
                }}
                QPushButton:pressed {{
                    background-color: #39FF70;
                    color: black;
                }}
            """)

            button.clicked.connect(
                lambda checked=False, cmd=command:
                self.command_requested.emit(cmd)
            )

            grid.addWidget(button, index // 3, index % 3)
