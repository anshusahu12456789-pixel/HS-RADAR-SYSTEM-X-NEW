
import math

from OpenGL.GL import *


class OrbitalEnvironment:

    def __init__(self):
        self.orbit_radius = 1.65
        self.orbit_angle = 0.0

    def update(self, speed=1.0):
        self.orbit_angle = (
            self.orbit_angle + speed
        ) % 360

    def satellite_position(self):
        angle = math.radians(self.orbit_angle)

        x = self.orbit_radius * math.cos(angle)
        y = 0.0
        z = self.orbit_radius * math.sin(angle)

        return x, y, z

    def draw_orbit(self):

        glColor3f(0.0, 0.65, 0.35)

        glBegin(GL_LINE_LOOP)

        for index in range(120):
            angle = 2.0 * math.pi * index / 120

            x = self.orbit_radius * math.cos(angle)
            z = self.orbit_radius * math.sin(angle)

            glVertex3f(x, 0.0, z)

        glEnd()

    def draw_satellite_position(self):

        x, y, z = self.satellite_position()

        glPushMatrix()
        glTranslatef(x, y, z)

        glColor3f(0.2, 0.8, 1.0)

        glPointSize(8)

        glBegin(GL_POINTS)
        glVertex3f(0, 0, 0)
        glEnd()

        glPopMatrix()
      
