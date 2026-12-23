# renderer/scene_manager.py

from .objects.base_object import BaseObject
from .objects.crane_base import CraneBase
from .objects.camera_marker import CameraMarker
from .objects.crane_model import CraneModel
from .objects.hook_position import HookPosition
from .objects.load_object import LoadObject
from .objects.obstacle_box import ObstacleBox
from .objects.jib_arm import JibArm
from .objects.tower import Tower
from .objects.counter_weight import Counterweight
from .objects.slung_weight import SlungWeight
from .objects.rotator_motor import RotatorMotor
from .objects.bounding_box import BoundingBox

class SceneManager:
    def __init__(self):
        # Initialize all scene objects here
        self.objects = []
        self._init_scene()

    def _init_scene(self):
        """Create initial scene with base crane model and dummy objects."""
        self.crane = CraneModel(id="main_crane", position=(0, 0, 0))
        self.objects.append(self.crane)

        # Add a sample bounding box for testing
        box = BoundingBox(id="bbox1", position=(2, 0, 1), size=(1, 1, 2))
        self.objects.append(box)

    def update_object(self, obj_id, position=None, rotation=None):
        """Update the position or rotation of an existing object."""
        # for obj in self.objects:
        #     if obj.id == obj_id:
        #         if position:
        #             obj.position = position
        #         if rotation:
        #             obj.rotation = rotation
        #         break
        if obj_id in self.objects:
            obj = self.objects[obj_id]
            if position:
                obj.position = position
            if rotation:
                obj.rotation = rotation
        else:
            print(f"Object with id {obj_id} does not exist in the scene.")

    def add_object(self, obj):
        """Dynamically add a new object to the scene."""
        if obj.id not in self.objects:
            self.objects[obj.id] = obj
        else:
            print(f"Object with id {obj.id} already exists in the scene.")

    def remove_object(self, obj_id):
        """Remove an object from the scene by ID."""
        if obj_id in self.objects:
            del self.objects[obj_id]
        else:
            print(f"Object with id {obj_id} does not exist in the scene.")

    def get_scene_data(self):
        # Returns a list of all objects' data
        return [obj.to_dict() for obj in self.objects]

    def get_object(self, obj_id: str):
        # Retrieve a specific object by its ID
        return self.objects.get(obj_id)

    def reset_scene(self):
        # Removes all objects from the scene
        self.objects.clear()