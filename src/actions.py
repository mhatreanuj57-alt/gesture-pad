"""Gesture -> keyboard actions with hold-to-trigger and cooldown."""

import json
import time
from pathlib import Path

from pynput.keyboard import Controller, Key

KEY_MAP = {
    "space": Key.space, "enter": Key.enter, "esc": Key.esc, "tab": Key.tab,
    "ctrl": Key.ctrl, "shift": Key.shift, "alt": Key.alt,
    "up": Key.up, "down": Key.down, "left": Key.left, "right": Key.right,
    "volume_up": Key.media_volume_up, "volume_down": Key.media_volume_down,
    "play_pause": Key.media_play_pause, "next": Key.media_next, "prev": Key.media_previous,
}

_config = None
_kb = Controller()


def load_config(path: Path = None) -> dict:
    global _config
    path = path or Path(__file__).parent.parent / "gestures.json"
    _config = json.loads(path.read_text(encoding="utf-8"))
    return _config


def _resolve(action: str):
    if action is None:
        return None
    action = action.strip().lower()
    if len(action) == 1:
        return action
    return KEY_MAP.get(action)


def trigger(gesture: str, hold_seconds: float = 0.12):
    """Press (and release) the key mapped to this gesture. Returns action or None."""
    if _config is None:
        load_config()
    action = _config.get(gesture)
    key = _resolve(action)
    if key is None:
        return None
    _kb.press(key)
    time.sleep(hold_seconds)
    _kb.release(key)
    return action
