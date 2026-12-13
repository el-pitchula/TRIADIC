"""Finite three-state labels.

These labels are not an algebra by themselves. Operations must be defined
separately before algebraic properties can be discussed.
"""
from enum import IntEnum


class TernaryState(IntEnum):
    """Three distinct labels represented by integer codes."""

    NEGATIVE = -1
    NEUTRAL = 0
    POSITIVE = 1


def all_states() -> tuple[TernaryState, ...]:
    """Return the states in ascending label order."""
    return (
        TernaryState.NEGATIVE,
        TernaryState.NEUTRAL,
        TernaryState.POSITIVE,
    )
