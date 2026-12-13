import numpy as np

from triadic.geometry.ternary import threefold_unit_vectors, rotate_configuration


def test_threefold_vectors_sum_to_zero():
    vectors = threefold_unit_vectors()
    assert vectors.shape == (2, 3)
    np.testing.assert_allclose(vectors.sum(axis=1), [0.0, 0.0], atol=1e-12)


def test_vectors_are_unit_length():
    vectors = threefold_unit_vectors()
    np.testing.assert_allclose(np.linalg.norm(vectors, axis=0), 1.0, atol=1e-12)


def test_rotation_preserves_pairwise_geometry():
    vectors = threefold_unit_vectors()
    rotated = rotate_configuration(vectors, 0.37)
    np.testing.assert_allclose(vectors.T @ vectors, rotated.T @ rotated, atol=1e-12)
