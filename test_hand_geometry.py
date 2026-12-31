from src.gestures import classify


def hand(*raised):
    points = [(0, 0, 0)] * 21
    points[9] = (0, 1, 0)
    points[4] = (-0.6, 0, 0)
    points[2] = (-0.8, 0, 0)
    for tip in (8, 12, 16, 20):
        points[tip - 2] = (0, 1, 0)
        points[tip] = (0, 2 if tip in raised else 0.5, 0)
    return points


def test_prefer_pinch_over_peace():
    points = hand(8, 12)
    points[4] = points[8]
    assert classify(points) == "pinch"


def test_preserve_a_point_after_scaling():
    points = [(x * 5, y * 5, z) for x, y, z in hand(8)]
    assert classify(points) == "point"


def test_preserve_a_fist_after_translation():
    points = [(x + 10, y - 10, z) for x, y, z in hand()]
    assert classify(points) == "fist"


def test_distinguish_thumb_extension_from_a_fist():
    points = hand()
    points[4] = (-1, 0, 0)
    assert classify(points) == "thumbs_up"


def test_handle_coincident_wrist_and_palm():
    points = hand(8)
    points[9] = points[0]
    assert classify(points) == "point"
