from triadic.algebra.states import TernaryState, all_states


def test_three_state_labels_are_distinct():
    states = all_states()
    assert len(states) == 3
    assert len(set(states)) == 3
    assert states == (
        TernaryState.NEGATIVE,
        TernaryState.NEUTRAL,
        TernaryState.POSITIVE,
    )
