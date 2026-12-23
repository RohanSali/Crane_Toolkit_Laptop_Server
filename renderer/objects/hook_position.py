# renderer/objects/hook_position.py

from .base_object import BaseObject

class HookPosition(BaseObject):
    def __init__(self, id, position=(0, 0, 0)):
        super().__init__(id, position, rotation=(0, 0, 0))

    def to_dict(self):
        return {
            "type": "hook_position",
            "id": self.id,
            "position": self.position
        }
