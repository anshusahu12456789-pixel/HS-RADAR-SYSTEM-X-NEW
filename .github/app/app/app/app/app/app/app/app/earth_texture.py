
from OpenGL.GL import *


class EarthTexture:

    def __init__(self):
        self.texture_id = None

    def load_texture(self, image_path):

        from PIL import Image

        image = Image.open(image_path).convert("RGB")
        image = image.transpose(Image.Transpose.FLIP_TOP_BOTTOM)

        width, height = image.size
        image_data = image.tobytes()

        self.texture_id = glGenTextures(1)

        glBindTexture(
            GL_TEXTURE_2D,
            self.texture_id
        )

        glTexParameteri(
            GL_TEXTURE_2D,
            GL_TEXTURE_MIN_FILTER,
            GL_LINEAR
        )

        glTexParameteri(
            GL_TEXTURE_2D,
            GL_TEXTURE_MAG_FILTER,
            GL_LINEAR
        )

        glTexImage2D(
            GL_TEXTURE_2D,
            0,
            GL_RGB,
            width,
            height,
            0,
            GL_RGB,
            GL_UNSIGNED_BYTE,
            image_data
        )

        return True

    def activate(self):

        if self.texture_id is not None:
            glEnable(GL_TEXTURE_2D)
            glBindTexture(
                GL_TEXTURE_2D,
                self.texture_id
            )

    def deactivate(self):
        glDisable(GL_TEXTURE_2D)
      
