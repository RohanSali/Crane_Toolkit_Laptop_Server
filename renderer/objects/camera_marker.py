# renderer/objects/camera_marker.py

from .base_object import BaseObject

class CameraMarker(BaseObject):
    def __init__(self, id, position=(0, 0, 0), rotation=(0, 0, 0), fov=60):
        super().__init__(id, position, rotation)
        self.fov = fov  # Field of view (in degrees)

    def to_dict(self):
        return {
            "type": "camera_marker",
            "id": self.id,
            "position": self.position,
            "rotation": self.rotation,
            "fov": self.fov
        }
