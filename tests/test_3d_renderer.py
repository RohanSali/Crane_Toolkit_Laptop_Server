# tests/test_renderer_output.py
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from renderer.render_engine import RenderEngine

def main():
    engine = RenderEngine()

    # Print the scene as formatted JSON
    scene_json = engine.get_scene_json()
    print("[SCENE JSON OUTPUT]")
    print(scene_json)

    # Optionally, write to file for external testing or use in frontend
    with open("tests/sample_scene.json", "w") as f:
        f.write(scene_json)
        print("\nScene data written to 'tests/sample_scene.json'")

if __name__ == "__main__":
    main()
