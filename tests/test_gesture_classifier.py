from math import nan

import pytest

from ultron.vision.gesture_classifier import GestureType, HandPoint, classify_gesture


def make_hand() -> list[HandPoint]:
    return [HandPoint(0.5, 0.7) for _ in range(21)]


def test_classifies_index_point() -> None:
    points = make_hand()
    points[8] = HandPoint(0.5, 0.1)
    points[6] = HandPoint(0.5, 0.5)
    assert classify_gesture(points) == GestureType.POINT


def test_classifies_victory() -> None:
    points = make_hand()
    points[8] = HandPoint(0.5, 0.1)
    points[6] = HandPoint(0.5, 0.5)
    points[12] = HandPoint(0.6, 0.1)
    points[10] = HandPoint(0.6, 0.5)
    assert classify_gesture(points) == GestureType.VICTORY


def test_classifies_open_palm() -> None:
    points = make_hand()
    for tip, joint in ((8, 6), (12, 10), (16, 14), (20, 18)):
        points[tip] = HandPoint(points[tip].x, 0.1)
        points[joint] = HandPoint(points[joint].x, 0.5)
    assert classify_gesture(points) == GestureType.PALM


def test_classifies_thumb_up() -> None:
    points = make_hand()
    points[4] = HandPoint(0.4, 0.1)
    points[3] = HandPoint(0.4, 0.4)
    points[2] = HandPoint(0.4, 0.6)
    assert classify_gesture(points) == GestureType.THUMB_UP


def test_returns_none_for_unrecognized_pose() -> None:
    assert classify_gesture(make_hand()) is None


def test_rejects_wrong_landmark_count() -> None:
    with pytest.raises(ValueError, match="exactly 21"):
        classify_gesture([HandPoint(0.0, 0.0)])


def test_rejects_non_finite_landmarks() -> None:
    points = make_hand()
    points[0] = HandPoint(0.0, nan)
    with pytest.raises(ValueError, match="finite"):
        classify_gesture(points)
