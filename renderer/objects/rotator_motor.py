from .base_object import BaseObject

class RotatorMotor(BaseObject):
    def __init__(self, id="rotator_motor", position=(0, 0, 0), rotation_speed=1, max_rotation=360):
        super().__init__(id, position, rotation=(0, 0, 0))
        self.rotation_speed = rotation_speed  # Speed of rotation (degrees per update)
        self.max_rotation = max_rotation  # Max rotation in degrees

    def to_dict(self):
        return {
            "type": "rotator_motor",
            "id": self.id,
            "position": self.position,
            "rotation_speed": self.rotation_speed,
            "max_rotation": self.max_rotation,
            "rotation": self.rotation
        }

    def rotate(self, delta_time):
        # Update the rotation angle based on the time delta and speed
        self.rotation[1] += self.rotation_speed * delta_time
        if self.rotation[1] >= self.max_rotation:
            self.rotation[1] -= self.max_rotation  # Loop rotation to avoid overflow
