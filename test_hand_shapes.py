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


def test_recognize_a_closed_fist():
    points = hand()
    assert classify(points) == "fist"


def test_recognize_an_isolated_index_finger():
    points = hand(8)
    assert classify(points) == "point"


def test_recognize_two_raised_fingers():
    points = hand(8, 12)
    assert classify(points) == "peace"


def test_recognize_four_raised_fingers():
    points = hand(8, 12, 16, 20)
    assert classify(points) == "open_palm"


def test_reject_an_isolated_ring_finger():
    points = hand(16)
    assert classify(points) == "unknown"
