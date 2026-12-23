# renderer/objects/bounding_box.py

from .base_object import BaseObject

class BoundingBox(BaseObject):
    def __init__(self, id="bounding_box", position=(0, 0, 0), size=(20, 10, 20), color=(0.8, 0.8, 0.8, 0.1)):
        super().__init__(id, position, rotation=(0, 0, 0))
        self.size = size  # (length, height, width)
        self.color = color  # RGBA format, default is semi-transparent gray

    def to_dict(self):
        return {
            "type": "bounding_box",
            "id": self.id,
            "position": self.position,
            "size": self.size,
            "color": self.color
        }
