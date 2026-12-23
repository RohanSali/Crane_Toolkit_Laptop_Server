from .base_object import BaseObject

class SlungWeight(BaseObject):
    def __init__(self, id="slung_weight", position=(0, 0, 0), weight=10, size=(2, 2, 2), color=(1, 0, 0)):
        super().__init__(id, position, rotation=(0, 0, 0))
        self.weight = weight
        self.size = size
        self.color = color

    def to_dict(self):
        return {
            "type": "slung_weight",
            "id": self.id,
            "position": self.position,
            "weight": self.weight,
            "size": self.size,
            "color": self.color,
            "rotation": self.rotation
        }

    def update_position(self, new_position):
        self.position = new_position
