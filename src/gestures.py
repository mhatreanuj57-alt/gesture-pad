"""Classify hand landmarks into gestures using simple geometry."""

import math

TIP_IDS = [4, 8, 12, 16, 20]
PIP_IDS = [3, 6, 10, 14, 18]


def _dist(a, b):
    return math.hypot(a[0] - b[0], a[1] - b[1])


def _finger_up(lm, tip, pip):
    return _dist(lm[tip], lm[0]) > _dist(lm[pip], lm[0]) * 1.08


def classify(lm) -> str:
    """lm: list of 21 (x, y, z). Returns gesture name."""
    palm = _dist(lm[0], lm[9]) or 1e-6

    fingers_up = [
        _dist(lm[4], lm[0]) > _dist(lm[2], lm[0]) * 1.05,
        _finger_up(lm, 8, 6),
        _finger_up(lm, 12, 10),
        _finger_up(lm, 16, 14),
        _finger_up(lm, 20, 18),
    ]
    pinch_gap = _dist(lm[4], lm[8]) / palm

    if pinch_gap < 0.32:
        return "pinch"
    if fingers_up[1] and fingers_up[2] and not fingers_up[3] and not fingers_up[4]:
        return "peace"
    if not any(fingers_up[1:]):
        if fingers_up[0]:
            return "thumbs_up"
        return "fist"
    if fingers_up[1] and not fingers_up[2] and not fingers_up[3] and not fingers_up[4]:
        return "point"
    if all(fingers_up[1:]):
        return "open_palm"
    return "unknown"


GESTURE_ORDER = ["pinch", "peace", "fist", "thumbs_up", "point", "open_palm"]
