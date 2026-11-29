
from PySide6.QtWidgets import QOpenGLWidget
from PySide6.QtCore import QTimer


class Aerospace3D(QOpenGLWidget):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.earth_rotation = 0.0
        self.satellite_rotation = 0.0
        self.aircraft_rotation = 0.0

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.animate)
        self.timer.start(30)

    def animate(self):
        self.earth_rotation = (
            self.earth_rotation + 0.3
        ) % 360

        self.satellite_rotation = (
            self.satellite_rotation + 1.2
        ) % 360

        self.aircraft_rotation = (
            self.aircraft_rotation + 0.5
        ) % 360

        self.update()

    def initializeGL(self):
        pass

    def resizeGL(self, width, height):
        pass

    def paintGL(self):
        pass
      
