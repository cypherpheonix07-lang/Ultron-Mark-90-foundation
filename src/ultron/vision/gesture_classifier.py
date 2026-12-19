"""Camera-independent hand-landmark gesture classification.

This module is an attributed, simplified adaptation of the gesture-classification
logic in JARVIS-ULTRA-AI-VERSION. It deliberately accepts landmarks only: it
does not open a camera, capture frames, initialize MediaPipe or trigger actions.

Upstream file:
  packages/core/src/jarvis_core/multimodal/gesture_inference.py
Upstream commit: ba509ed86ebec5c288333fa4e4bf84325498947a
Copyright (c) 2023 rajkishorbgp
See licenses/JARVIS-ULTRA-MIT.txt and NOTICE.
"""

from collections.abc import Sequence
from dataclasses import dataclass
from enum import StrEnum
from math import isfinite


class GestureType(StrEnum):
    """Gesture labels produced by the lightweight landmark classifier."""

    VICTORY = "victory"
    THUMB_UP = "thumb_up"
    PALM = "palm"
    POINT = "point"


@dataclass(frozen=True, slots=True)
class HandPoint:
    """A normalized 2D hand-landmark coordinate."""

    x: float
    y: float


def classify_gesture(points: Sequence[HandPoint]) -> GestureType | None:
    """Classify 21 normalized hand landmarks.

    The expected ordering follows the MediaPipe Hands landmark convention.
    Returns None for an unrecognized hand pose.

    This is a heuristic classifier, not a biometric identity system. It is
    designed for opt-in gesture controls after a separate capture component
    has obtained user permission.
    """
    if len(points) != 21:
        raise ValueError("A hand requires exactly 21 landmarks.")

    if any(not isfinite(point.x) or not isfinite(point.y) for point in points):
        raise ValueError("Hand landmarks must contain finite coordinates.")

    index_up = points[8].y < points[6].y
    middle_up = points[12].y < points[10].y
    ring_up = points[16].y < points[14].y
    pinky_up = points[20].y < points[18].y
    thumb_up = points[4].y < points[3].y and points[4].y < points[2].y

    if index_up and middle_up and not ring_up and not pinky_up:
        return GestureType.VICTORY
    if thumb_up and not index_up and not middle_up and not ring_up and not pinky_up:
        return GestureType.THUMB_UP
    if index_up and middle_up and ring_up and pinky_up:
        return GestureType.PALM
    if index_up and not middle_up and not ring_up and not pinky_up:
        return GestureType.POINT
    return None
