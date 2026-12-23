# renderer/objects/base_object.py

from abc import ABC, abstractmethod

class BaseObject(ABC):
    def __init__(self, id, position=(0, 0, 0), rotation=(0, 0, 0)):
        self.id = id
        self.position = position  # (x, y, z)
        self.rotation = rotation  # (rx, ry, rz)

    @abstractmethod
    def to_dict(self):
        """Convert object to dict for rendering or serialization."""
        pass
