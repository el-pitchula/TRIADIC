"""Reference planar geometry with threefold rotational symmetry."""
import numpy as np
from numpy.typing import NDArray

FloatArray = NDArray[np.float64]


def threefold_unit_vectors() -> FloatArray:
    """Return three unit column vectors separated by 120 degrees."""
    angles = np.array([0.0, 2.0 * np.pi / 3.0, 4.0 * np.pi / 3.0])
    return np.vstack((np.cos(angles), np.sin(angles))).astype(float)


def rotation_matrix_2d(angle_rad: float) -> FloatArray:
    """Return the counterclockwise 2D rotation matrix."""
    c, s = np.cos(angle_rad), np.sin(angle_rad)
    return np.array([[c, -s], [s, c]], dtype=float)


def rotate_configuration(vectors: FloatArray, angle_rad: float) -> FloatArray:
    """Rotate a 2xN vector configuration counterclockwise."""
    vectors = np.asarray(vectors, dtype=float)
    if vectors.ndim != 2 or vectors.shape[0] != 2:
        raise ValueError("vectors must have shape (2, N)")
    return rotation_matrix_2d(angle_rad) @ vectors
