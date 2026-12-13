"""Dimensionless spin-1 angular momentum matrices.

Basis ordering: |+1>, |0>, |-1>. Matrices represent S_i / hbar.
"""
import numpy as np
from numpy.typing import NDArray

ComplexArray = NDArray[np.complex128]


def spin_one_operators() -> tuple[ComplexArray, ComplexArray, ComplexArray]:
    """Return dimensionless (Sx, Sy, Sz) matrices."""
    root_two = np.sqrt(2.0)
    sx = np.array(
        [[0, 1, 0], [1, 0, 1], [0, 1, 0]], dtype=complex
    ) / root_two
    sy = np.array(
        [[0, -1j, 0], [1j, 0, -1j], [0, 1j, 0]], dtype=complex
    ) / root_two
    sz = np.diag([1.0, 0.0, -1.0]).astype(complex)
    return sx, sy, sz


def commutator(a: ComplexArray, b: ComplexArray) -> ComplexArray:
    """Return [A, B] = AB - BA."""
    return a @ b - b @ a


def spin_squared() -> ComplexArray:
    """Return Sx^2 + Sy^2 + Sz^2 in dimensionless units."""
    sx, sy, sz = spin_one_operators()
    return sx @ sx + sy @ sy + sz @ sz
