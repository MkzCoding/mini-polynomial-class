import pytest
from polynomials.polynomial import Polynomial
def test_addition():
    p1 = Polynomial([3,2])
    p2 = Polynomial([1,4,5])
    assert (p1 + p2) == Polynomial([4,6,5])

def test_multiplication():
    p1 = Polynomial([3,2])
    p2 = Polynomial([1,4,5])
    assert (p1 * p2) == Polynomial([3,14,23,10])

def test_repr():
    p = Polynomial([0,2,0,5])
    assert repr(p) == "2x+5x^3"