
import math

from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QPainter, QColor, QPen
from PySide6.QtWidgets import QWidget


class RadarDisplay(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.setMinimumSize(350, 350)

        self.angle = 0
        self.targets = []

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_sweep)
        self.timer.start(35)

    def update_sweep(self):
        self.angle = (self.angle + 2) % 360
        self.update()

    def set_targets(self, targets):
        self.targets = targets
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        painter.fillRect(self.rect(), QColor("#020A05"))

        size = min(self.width(), self.height())
        center_x = self.width() / 2
        center_y = self.height() / 2
        radius = size * 0.43

        green = QColor("#39FF70")

        painter.setPen(QPen(green, 1))

        for fraction in (0.25, 0.50, 0.75, 1.0):
            painter.drawEllipse(
                int(center_x - radius * fraction),
                int(center_y - radius * fraction),
                int(radius * 2 * fraction),
                int(radius * 2 * fraction)
            )

        painter.drawLine(
            int(center_x - radius),
            int(center_y),
            int(center_x + radius),
            int(center_y)
        )

        painter.drawLine(
            int(center_x),
            int(center_y - radius),
            int(center_x),
            int(center_y + radius)
        )

        sweep_angle = math.radians(self.angle)

        end_x = center_x + radius * math.cos(sweep_angle)
        end_y = center_y - radius * math.sin(sweep_angle)

        painter.setPen(QPen(green, 2))
        painter.drawLine(
            int(center_x),
            int(center_y),
            int(end_x),
            int(end_y)
        )

        for x, y in self.targets:
            painter.setBrush(QColor("#39FF70"))
            painter.drawEllipse(int(x), int(y), 6, 6)
          
