# renderer/objects/crane_model.py

from .base_object import BaseObject

class CraneModel(BaseObject):
    def __init__(self, id="crane", position=(0, 0, 0), rotation=(0, 0, 0), size=(2, 10, 2)):
        super().__init__(id, position, rotation)
        self.size = size  # (width, height, depth)

    def to_dict(self):
        return {
            "type": "crane",
            "id": self.id,
            "position": self.position,
            "rotation": self.rotation,
            "size": self.size
        }
