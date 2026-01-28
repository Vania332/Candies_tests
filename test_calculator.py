from main import Calculator
from contextlib import nullcontext 
import pytest



class TestCalculator:
    @pytest.mark.parametrize(
        "x, y, res, expectation",
        [
            (0, "0", 1, pytest.raises(TypeError)),
            (0, 1, 0, nullcontext()),
            (1, 0, 0.5, pytest.raises(ZeroDivisionError)),
            (5, "-1", -5, pytest.raises(TypeError)),
        ]
    )
    def test_devide(self, x, y, res, expectation):
        with expectation: 
            assert Calculator().devide(x, y) == res
        
    @pytest.mark.parametrize(
        "x, y, res, expectation",
        [
            (1, 2, 3, nullcontext()),
            (3, 2, 5, nullcontext()),
            (5, "-1", 4, pytest.raises(TypeError)),
        ]
    )
    def test_add(self, x, y, res, expectation):
        with expectation:
            assert Calculator().add(x,y) == res
        
        