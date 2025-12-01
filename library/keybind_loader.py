import toml
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent.resolve()

config_path = BASE_DIR / "config.toml"


def normalize_gesture_string(gesture_str):
    parts = gesture_str.split("+")
    parts = sorted(set(parts))
    return "+".join(parts)


def load_keybinds(path=config_path):
    config = toml.load(path)
    single = config.get("single", {})
    combined = config.get("combined", {})

    keybind_map = {}

    # Normalize single gestures (they remain the same)
    for gesture, key in single.items():
        keybind_map[gesture] = key

    # Normalize combined gestures
    for gesture, key in combined.items():
        norm_gesture = normalize_gesture_string(gesture)
        keybind_map[norm_gesture] = key

    return keybind_map
