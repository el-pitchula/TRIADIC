import numpy as np
import pytest

from triadic.quaternions.rotations import (
    from_axis_angle,
    multiply,
    normalize,
    rotate_vector,
)


def test_z_axis_quarter_turn():
    q = from_axis_angle([0, 0, 1], np.pi / 2)
    result = rotate_vector(q, [1, 0, 0])
    np.testing.assert_allclose(result, [0, 1, 0], atol=1e-12)


def test_rotation_preserves_vector_norm():
    q = from_axis_angle([1, 2, 3], 1.23)
    vector = np.array([2.0, -1.0, 4.0])
    result = rotate_vector(q, vector)
    assert np.linalg.norm(result) == pytest.approx(np.linalg.norm(vector))


def test_normalization_rejects_zero_quaternion():
    with pytest.raises(ValueError):
        normalize([0, 0, 0, 0])


def test_hamilton_product_is_not_commutative_for_basis_units():
    i = np.array([0, 1, 0, 0], dtype=float)
    j = np.array([0, 0, 1, 0], dtype=float)
    np.testing.assert_allclose(multiply(i, j), [0, 0, 0, 1])
    np.testing.assert_allclose(multiply(j, i), [0, 0, 0, -1])

def test_normalization_returns_unit_quaternion():
    q = np.array([2.0, 0.0, 0.0, 0.0])

    result = normalize(q)

    np.testing.assert_allclose(result, [1.0, 0.0, 0.0, 0.0])
    assert np.linalg.norm(result) == pytest.approx(1.0)