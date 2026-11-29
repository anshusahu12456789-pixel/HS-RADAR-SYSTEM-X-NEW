
from collections import deque

from PySide6.QtCore import Qt
from PySide6.QtGui import QPainter, QColor, QPen, QFont
from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel


class AnalyticsDisplay(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.distances = deque(maxlen=100)
        self.angles = deque(maxlen=100)

        self.setMinimumHeight(190)

        layout = QVBoxLayout(self)

        heading = QLabel("LIVE ANALYTICAL MONITOR")
        heading.setAlignment(Qt.AlignmentFlag.AlignCenter)
        heading.setStyleSheet(
            "color: #39FF70; font-size: 15px; font-weight: bold;"
        )

        self.status = QLabel("WAITING FOR ARDUINO DATA")
        self.status.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.status.setStyleSheet("color: #39DDF0;")

        layout.addWidget(heading)
        layout.addWidget(self.status)
        layout.addWidget(self, 1)

    def add_reading(self, distance, angle):
        self.distances.append(float(distance))
        self.angles.append(float(angle))

        self.status.setText(
            f"DISTANCE: {distance} cm     ANGLE: {angle}°"
        )
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        painter.fillRect(self.rect(), QColor("#06120D"))

        area = self.rect().adjusted(12, 12, -12, -12)

        painter.setPen(QPen(QColor("#24533A"), 1))

        for i in range(1, 5):
            y = area.top() + i * area.height() // 5
            painter.drawLine(area.left(), y, area.right(), y)

        self.draw_graph(
            painter, area, self.distances, QColor("#39FF70")
        )

    def draw_graph(self, painter, area, values, color):
        if len(values) < 2:
            return

        low = min(values)
        high = max(values)

        if high == low:
            high += 1

        points = []

        for i, value in enumerate(values):
            x = area.left() + i * area.width() / (len(values) - 1)
            y = area.bottom() - (
                (value - low) / (high - low)
            ) * area.height()

            points.append((int(x), int(y)))

        painter.setPen(QPen(color, 2))

        for i in range(1, len(points)):
            painter.drawLine(
                points[i - 1][0], points[i - 1][1],
                points[i][0], points[i][1]
            )
          
