# renderer/objects/load_object.py

from .base_object import BaseObject

class LoadObject(BaseObject):
    def __init__(self, id, position=(0, 0, 0), size=(1, 1, 1)):
        super().__init__(id, position, rotation=(0, 0, 0))
        self.size = size  # width, height, depth

    def to_dict(self):
        return {
            "type": "load_object",
            "id": self.id,
            "position": self.position,
            "size": self.size
        }
