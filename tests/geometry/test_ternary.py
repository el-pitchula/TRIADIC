import pytest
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


def test_vectors_are_separated_by_120_degrees():
    vectors = threefold_unit_vectors()
    gram_matrix = vectors.T @ vectors

    expected = np.array([
        [1.0, -0.5, -0.5],
        [-0.5, 1.0, -0.5],
        [-0.5, -0.5, 1.0],
    ])

    np.testing.assert_allclose(gram_matrix, expected, atol=1e-12)


def test_rotation_preserves_vector_lengths():
    vectors = threefold_unit_vectors()
    rotated = rotate_configuration(vectors, np.pi / 7)

    original_lengths = np.linalg.norm(vectors, axis=0)
    rotated_lengths = np.linalg.norm(rotated, axis=0)

    np.testing.assert_allclose(
        rotated_lengths, original_lengths, atol=1e-12
    )


def test_rotation_rejects_invalid_vector_shape():
    with pytest.raises(ValueError):
        rotate_configuration(np.array([1.0, 2.0, 3.0]), 0.5)
