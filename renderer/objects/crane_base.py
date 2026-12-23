# renderer/objects/crane_base.py

from .base_object import BaseObject

class CraneBase(BaseObject):
    def __init__(self, id="crane_base", position=(0, 0, 0), size=(3, 0.5, 3)):
        super().__init__(id, position, rotation=(0, 0, 0))
        self.size = size  # length, height, width

    def to_dict(self):
        return {
            "type": "crane_base",
            "id": self.id,
            "position": self.position,
            "size": self.size
        }
