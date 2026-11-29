
from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QFont


class AerospaceDisplay(QWidget):
    def __init__(self, title, parent=None):
        super().__init__(parent)

        self.title = title
        self.rotation = 0

        self.setMinimumSize(250, 300)

        layout = QVBoxLayout(self)

        heading = QLabel(title)
        heading.setAlignment(Qt.AlignmentFlag.AlignCenter)
        heading.setFont(QFont("Arial", 13, QFont.Weight.Bold))
        heading.setStyleSheet("color: #39FF70;")

        self.scene = QLabel("3D AEROSPACE SCENE")
        self.scene.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.scene.setStyleSheet("""
            background-color: #071522;
            color: #39DDF0;
            border: 1px solid #168B80;
            border-radius: 12px;
            font-size: 18px;
            font-weight: bold;
        """)

        layout.addWidget(heading)
        layout.addWidget(self.scene, 1)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.animate)
        self.timer.start(50)

    def animate(self):
        self.rotation = (self.rotation + 2) % 360

        self.scene.setText(
            f"{self.title}\n\nROTATION: {self.rotation}°"
        )
      
