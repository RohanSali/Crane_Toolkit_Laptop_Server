# renderer/render_engine.py

import json
from renderer.scene_manager import SceneManager

class RenderEngine:
    def __init__(self):
        self.scene_manager = SceneManager()

    def get_scene_data(self):
        """Return the current scene as a dictionary."""
        scene_data = self.scene_manager.get_scene_data()
        return scene_data

    def get_scene_json(self):
        """Return the current scene as a JSON string (for WebSocket or front-end)."""
        scene_data = self.get_scene_data()
        return json.dumps(scene_data, indent=2)

    def update_object(self, object_id, **kwargs):
        """Update a specific object in the scene."""
        self.scene_manager.update_object(object_id, **kwargs)

    def add_object(self, obj):
        """Add a new object to the scene (if not already present)."""
        self.scene_manager.add_object(obj)

    def remove_object(self, object_id):
        """Remove an object from the scene."""
        self.scene_manager.remove_object(object_id)
