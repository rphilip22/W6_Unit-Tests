from example_1 import square
import pytest

def test_square_positive():
        assert square(2) == 4
def test_square_negative():
        assert square(-3) == 9
def test_square_zero():
        assert square(0) == 0

def test_square_string():
        with pytest.raises(TypeError):
                square("cat")

def main():
    test_square_positive()
    test_square_negative()
    test_square_zero()

if __name__ == "__main__":
    main()