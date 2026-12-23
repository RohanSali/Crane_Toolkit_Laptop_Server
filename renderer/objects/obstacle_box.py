# renderer/objects/obstacle_box.py

from .base_object import BaseObject

class ObstacleBox(BaseObject):
    def __init__(self, id, position=(0, 0, 0), rotation=(0, 0, 0), size=(1, 1, 1), label=""):
        super().__init__(id, position, rotation)
        self.size = size  # (width, height, depth)
        self.label = label

    def to_dict(self):
        return {
            "type": "obstacle_box",
            "id": self.id,
            "position": self.position,
            "rotation": self.rotation,
            "size": self.size,
            "label": self.label
        }
