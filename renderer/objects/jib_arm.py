from math import sin, cos, radians
from .base_object import BaseObject

class JibArm(BaseObject):
    def __init__(self, id="jib_arm", position=(0, 0, 0), length=10, angle=0, color=(0.8, 0.1, 0.1)):
        super().__init__(id, position, rotation=(0, angle, 0))
        self.length = length  # Length of the jib arm
        self.color = color  # RGB color of the jib arm

    def to_dict(self):
        return {
            "type": "jib_arm",
            "id": self.id,
            "position": self.position,
            "length": self.length,
            "color": self.color,
            "rotation": self.rotation
        }

    def get_position(self):
        # Calculate the endpoint of the jib arm based on angle and length
        x = self.length * cos(radians(self.rotation[1]))
        y = self.length * sin(radians(self.rotation[1]))
        return (x, y)
