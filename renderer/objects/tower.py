from .base_object import BaseObject

class Tower(BaseObject):
    def __init__(self, id="tower", position=(0, 0, 0), height=30, base_width=2, color=(0.5, 0.5, 0.5)):
        super().__init__(id, position, rotation=(0, 0, 0))
        self.height = height
        self.base_width = base_width
        self.color = color

    def to_dict(self):
        return {
            "type": "tower",
            "id": self.id,
            "position": self.position,
            "height": self.height,
            "base_width": self.base_width,
            "color": self.color,
            "rotation": self.rotation
        }
