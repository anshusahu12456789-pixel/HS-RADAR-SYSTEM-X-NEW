
import math

from OpenGL.GL import *
from OpenGL.GLU import *

from PySide6.QtWidgets import QOpenGLWidget
from PySide6.QtCore import QTimer


class SatelliteRenderer(QOpenGLWidget):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.orbit_angle = 0.0

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.animate)
        self.timer.start(30)

    def animate(self):
        self.orbit_angle = (
            self.orbit_angle + 1.0
        ) % 360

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

    def paintGL(self):
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

        glLoadIdentity()
        glTranslatef(0.0, 0.0, -5.0)

        # Satellite orbital rotation
        glRotatef(
            self.orbit_angle,
            0.0, 1.0, 0.0
        )

        # Satellite body
        glPushMatrix()
        glScalef(0.25, 0.18, 0.18)

        glColor3f(0.75, 0.78, 0.82)

        body = gluNewQuadric()
        gluSphere(body, 1.0, 24, 24)
        gluDeleteQuadric(body)

        glPopMatrix()

        # Left solar panel
        glPushMatrix()
        glTranslatef(-0.55, 0.0, 0.0)
        glScalef(0.45, 0.025, 0.25)

        glColor3f(0.05, 0.25, 0.85)
        self.draw_panel()

        glPopMatrix()

        # Right solar panel
        glPushMatrix()
        glTranslatef(0.55, 0.0, 0.0)
        glScalef(0.45, 0.025, 0.25)

        glColor3f(0.05, 0.25, 0.85)
        self.draw_panel()

        glPopMatrix()

    def draw_panel(self):
        glBegin(GL_QUADS)

        glVertex3f(-1, -1, 0)
        glVertex3f(1, -1, 0)
        glVertex3f(1, 1, 0)
        glVertex3f(-1, 1, 0)

        glEnd()
      
