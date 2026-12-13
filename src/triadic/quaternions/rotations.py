"""Scalar-first quaternion utilities for 3D rotations.

A quaternion is represented as [w, x, y, z]. Rotation functions expect
unit quaternions unless otherwise documented.
"""
import numpy as np
from numpy.typing import ArrayLike, NDArray

FloatArray = NDArray[np.float64]


def normalize(q: ArrayLike) -> FloatArray:
    """Return a normalized scalar-first quaternion."""
    arr = np.asarray(q, dtype=float)
    if arr.shape != (4,):
        raise ValueError("quaternion must have shape (4,)")
    norm = np.linalg.norm(arr)
    if np.isclose(norm, 0.0):
        raise ValueError("zero quaternion cannot be normalized")
    return arr / norm


def conjugate(q: ArrayLike) -> FloatArray:
    """Return the quaternion conjugate."""
    arr = np.asarray(q, dtype=float)
    if arr.shape != (4,):
        raise ValueError("quaternion must have shape (4,)")
    return np.array([arr[0], -arr[1], -arr[2], -arr[3]], dtype=float)


def multiply(q1: ArrayLike, q2: ArrayLike) -> FloatArray:
    """Return the Hamilton product q1*q2 (scalar-first convention)."""
    a = np.asarray(q1, dtype=float)
    b = np.asarray(q2, dtype=float)
    if a.shape != (4,) or b.shape != (4,):
        raise ValueError("quaternions must have shape (4,)")
    w1, x1, y1, z1 = a
    w2, x2, y2, z2 = b
    return np.array([
        w1*w2 - x1*x2 - y1*y2 - z1*z2,
        w1*x2 + x1*w2 + y1*z2 - z1*y2,
        w1*y2 - x1*z2 + y1*w2 + z1*x2,
        w1*z2 + x1*y2 - y1*x2 + z1*w2,
    ], dtype=float)


def from_axis_angle(axis: ArrayLike, angle_rad: float) -> FloatArray:
    """Construct a unit quaternion from an axis and angle in radians."""
    axis_arr = np.asarray(axis, dtype=float)
    if axis_arr.shape != (3,):
        raise ValueError("axis must have shape (3,)")
    norm = np.linalg.norm(axis_arr)
    if np.isclose(norm, 0.0):
        raise ValueError("rotation axis must be nonzero")
    unit_axis = axis_arr / norm
    half = angle_rad / 2.0
    return np.concatenate(([np.cos(half)], unit_axis * np.sin(half)))


def rotate_vector(q: ArrayLike, vector: ArrayLike) -> FloatArray:
    """Rotate a 3D vector using q*(0,v)*q_conjugate for unit q."""
    unit_q = normalize(q)
    v = np.asarray(vector, dtype=float)
    if v.shape != (3,):
        raise ValueError("vector must have shape (3,)")
    pure = np.concatenate(([0.0], v))
    rotated = multiply(multiply(unit_q, pure), conjugate(unit_q))
    return rotated[1:]
