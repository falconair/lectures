from hypothesis import given
from hypothesis import strategies as st

@given(st.integers())
def test_negation_is_involution(n): #<=== Notice the parameter `n` will be filled with integers
    assert n >= -1000
