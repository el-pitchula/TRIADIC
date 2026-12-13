import numpy as np

from triadic.quantum.spin_one import (
    commutator,
    spin_one_operators,
    spin_squared,
)


def test_spin_operators_are_hermitian():
    for operator in spin_one_operators():
        np.testing.assert_allclose(operator.conj().T, operator, atol=1e-12)


def test_spin_z_spectrum():
    _, _, sz = spin_one_operators()
    np.testing.assert_allclose(np.linalg.eigvalsh(sz), [-1, 0, 1], atol=1e-12)


def test_spin_commutation_relations():
    sx, sy, sz = spin_one_operators()
    np.testing.assert_allclose(commutator(sx, sy), 1j * sz, atol=1e-12)
    np.testing.assert_allclose(commutator(sy, sz), 1j * sx, atol=1e-12)
    np.testing.assert_allclose(commutator(sz, sx), 1j * sy, atol=1e-12)


def test_spin_squared_casimir_identity():
    np.testing.assert_allclose(spin_squared(), 2 * np.eye(3), atol=1e-12)


def test_all_spin_operators_have_correct_dimensions():
    for operator in spin_one_operators():
        assert operator.shape == (3, 3)


def test_spin_x_and_y_spectra():
    sx, sy, _ = spin_one_operators()

    expected = [-1, 0, 1]

    np.testing.assert_allclose(
        np.linalg.eigvalsh(sx), expected, atol=1e-12
    )

    np.testing.assert_allclose(
        np.linalg.eigvalsh(sy), expected, atol=1e-12
    )
