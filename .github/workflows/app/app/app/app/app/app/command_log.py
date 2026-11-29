
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QTextEdit,
    QLabel
)
from PySide6.QtCore import Qt


class CommandLog(QWidget):

    def __init__(self, parent=None):
        super().__init__(parent)

        layout = QVBoxLayout(self)

        self.heading = QLabel("SYSTEM COMMAND LOG")
        self.heading.setAlignment(Qt.AlignCenter)
        self.heading.setStyleSheet("""
            color: #39ff14;
            font-size: 16px;
            font-weight: bold;
            padding: 8px;
        """)

        self.log = QTextEdit()
        self.log.setReadOnly(True)
        self.log.setStyleSheet("""
            QTextEdit {
                background-color: #07120b;
                color: #39ff14;
                border: 1px solid #1b8f36;
                font-family: Consolas;
                font-size: 12px;
                padding: 8px;
            }
        """)

        layout.addWidget(self.heading)
        layout.addWidget(self.log)

        self.add_message("HS RADAR SYSTEM X INITIALIZED")
        self.add_message("COMMAND LOG READY")

    def add_message(self, message):
        self.log.append(f"> {message}")

    def clear_log(self):
        self.log.clear()
        self.add_message("LOG CLEARED")
      
