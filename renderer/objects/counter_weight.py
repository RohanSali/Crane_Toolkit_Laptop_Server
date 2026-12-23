from .base_object import BaseObject

class Counterweight(BaseObject):
    def __init__(self, id="counterweight", position=(0, 0, 0), weight=5, color=(0.2, 0.2, 0.2)):
        super().__init__(id, position, rotation=(0, 0, 0))
        self.weight = weight
        self.color = color

    def to_dict(self):
        return {
            "type": "counterweight",
            "id": self.id,
            "position": self.position,
            "weight": self.weight,
            "color": self.color,
            "rotation": self.rotation
        }
