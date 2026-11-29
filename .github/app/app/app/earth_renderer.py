
import math

from OpenGL.GL import *
from OpenGL.GLU import *

from PySide6.QtWidgets import QOpenGLWidget
from PySide6.QtCore import QTimer


class EarthRenderer(QOpenGLWidget):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.rotation = 0.0

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.animate)
        self.timer.start(30)

    def animate(self):
        self.rotation = (self.rotation + 0.25) % 360
        self.update()

    def initializeGL(self):
        glClearColor(0.005, 0.015, 0.035, 1.0)
        glEnable(GL_DEPTH_TEST)
        glEnable(GL_LIGHTING)
        glEnable(GL_LIGHT0)
        glEnable(GL_COLOR_MATERIAL)

        glLightfv(
            GL_LIGHT0,
            GL_POSITION,
            [2.0, 2.0, 3.0, 1.0]
        )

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

    def paintGL(self):
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

        glLoadIdentity()
        glTranslatef(0.0, 0.0, -4.0)
        glRotatef(self.rotation, 0.0, 1.0, 0.0)

        glColor3f(0.05, 0.35, 0.85)

        sphere = gluNewQuadric()
        gluSphere(sphere, 1.0, 48, 48)
        gluDeleteQuadric(sphere)
      
