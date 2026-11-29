
from OpenGL.GL import *
from OpenGL.GLU import *

from PySide6.QtWidgets import QOpenGLWidget
from PySide6.QtCore import QTimer


class AircraftRenderer(QOpenGLWidget):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.rotation = 0.0

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.animate)
        self.timer.start(30)

    def animate(self):
        self.rotation = (self.rotation + 0.5) % 360
        self.update()

    def initializeGL(self):
        glClearColor(0.005, 0.015, 0.035, 1.0)
        glEnable(GL_DEPTH_TEST)

    def resizeGL(self, width, height):
        glViewport(0, 0, width, height)

        glMatrixMode(GL_PROJECTION)
        glLoadIdentity()

        gluPerspective(
            45.0,
            width / max(height, 1),
            0.1,
            100.0
        )

        glMatrixMode(GL_MODELVIEW)

    def draw_triangle(self, points):
        glBegin(GL_TRIANGLES)

        for point in points:
            glVertex3f(*point)

        glEnd()

    def paintGL(self):
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

        glLoadIdentity()
        glTranslatef(0.0, 0.0, -5.0)
        glRotatef(self.rotation, 0.0, 1.0, 0.0)

        glColor3f(0.45, 0.50, 0.55)

        # Aircraft central fuselage
        glBegin(GL_TRIANGLES)

        glVertex3f(0.0, 0.0, 1.5)
        glVertex3f(-0.18, -0.12, -0.8)
        glVertex3f(0.18, -0.12, -0.8)

        glVertex3f(0.0, 0.0, 1.5)
        glVertex3f(0.18, 0.12, -0.8)
        glVertex3f(-0.18, 0.12, -0.8)

        glEnd()

        # Left wing
        glColor3f(0.32, 0.38, 0.44)

        self.draw_triangle([
            (0.0, 0.0, 0.45),
            (-1.35, 0.0, -0.65),
            (-0.12, 0.0, -0.45)
        ])

        # Right wing
        self.draw_triangle([
            (0.0, 0.0, 0.45),
            (1.35, 0.0, -0.65),
            (0.12, 0.0, -0.45)
        ])

        # Tail fin
        glColor3f(0.22, 0.30, 0.36)

        self.draw_triangle([
            (0.0, 0.0, -0.55),
            (0.0, 0.65, -1.0),
            (0.0, 0.0, -1.2)
        ])
      
