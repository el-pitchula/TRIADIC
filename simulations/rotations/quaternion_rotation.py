
"""Demonstrate a quaternion rotation of a 3D vector."""
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from triadic.quaternions.rotations import from_axis_angle, rotate_vector  # noqa: E402

axis = np.array([0.0, 0.0, 1.0])
angle = np.pi / 2
initial = np.array([1.0, 0.0, 0.0])
q = from_axis_angle(axis, angle)
rotated = rotate_vector(q, initial)

print(f"Quaternion [w, x, y, z]: {q}")
print(f"Initial vector: {initial}")
print(f"Rotated vector: {rotated}")
