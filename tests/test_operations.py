import pytest
from typing import Union
from app.operations import Operations

Number = Union[int, float]

@pytest.mark.parametrize(
    "a, b, expected",
    [
        (2, 3, 5),
        (0, 0, 0),
        (-1, 1, 0),
        (2.5, 3.5, 6.0),
        (-2.5, 3.5, 1.0),
        (500, 500, 1000)
    ],
    ids=[
        "add_two_positive_integers",
        "add_two_zeros",
        "add_negative_and_positive_integer",
        "add_two_positive_floats",
        "add_negative_float_and_positive_float",
        "add_two_big_numbers"
    ]
)

def test_addition(a: Number, b: Number, expected: Number) -> None:
    # Create an instance of the Operations class
    
    # Call the 'addition' method with the provided arguments
    result = Operations.addition(a, b)
    
    # Assert that the result of addition(a, b) matches the expected value
    assert result == expected, f"Expected addition({a}, {b}) to be {expected}, but got {result}"


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (5, 3, 2),           
        (0, 0, 0),           
        (-5, -3, -2),        
        (10.5, 5.5, 5.0),    
        (-10.5, -5.5, -5.0),
        (1000, -1000, 2000) 
    ],
    ids=[
        "subtract_smaller_positive_integer_from_larger",
        "subtract_two_zeros",
        "subtract_negative_integer_from_negative_integer",
        "subtract_two_positive_floats",
        "subtract_two_negative_floats",
        "subtract_negative_positive"
    ]
)
def test_subtraction(a: Number, b: Number, expected: Number) -> None:
    # Create an instance of the Operations class
    
    # Call the 'subtraction' method with the provided arguments
    result = Operations().subtraction(a, b)
    
    # Assert that the result of subtraction(a, b) matches the expected value
    assert result == expected, f"Expected subtraction({a}, {b}) to be {expected}, but got {result}"


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (2, 3, 6),           # Test multiplying two positive integers
        (0, 10, 0),          # Test multiplying zero with a positive integer
        (-2, -3, 6),         # Test multiplying two negative integers
        (2.5, 4.0, 10.0),    # Test multiplying two positive floats
        (-2.5, 4.0, -10.0),  # Test multiplying a negative float with a positive float
        (100, 100, 10000)
    ],
    ids=[
        "multiply_two_positive_integers",
        "multiply_zero_with_positive_integer",
        "multiply_two_negative_integers",
        "multiply_two_positive_floats",
        "multiply_negative_float_with_positive_float",
        "multiply_big_numbers"
    ]
)
def test_multiplication(a: Number, b: Number, expected: Number) -> None:
    
    # Call the 'multiplication' method with the provided arguments
    result = Operations.multiplication(a, b)
    
    # Assert that the result of multiplication(a, b) matches the expected value
    assert result == expected, f"Expected multiplication({a}, {b}) to be {expected}, but got {result}"



@pytest.mark.parametrize(
    "a, b, expected",
    [
        (6, 3, 2.0),           # Test dividing two positive integers
        (-6, -3, 2.0),         # Test dividing two negative integers
        (6.0, 3.0, 2.0),       # Test dividing two positive floats
        (-6.0, 3.0, -2.0),     # Test dividing a negative float by a positive float
        (0, 5, 0.0),            # Test dividing zero by a positive integer
        (98, 2, 49)
    ],
    ids=[
        "divide_two_positive_integers",
        "divide_two_negative_integers",
        "divide_two_positive_floats",
        "divide_negative_float_by_positive_float",
        "divide_zero_by_positive_integer",
        "divide_90s"
    ]
)
def test_division(a: Number, b: Number, expected: float) -> None:
    
    # Call the 'division' method with the provided arguments
    result = Operations.division(a, b)
    
    # Assert that the result of division(a, b) matches the expected value
    assert result == expected, f"Expected division({a}, {b}) to be {expected}, but got {result}"




# ---------------------------------------------
# Negative Test Case: Division by Zero
# ---------------------------------------------

@pytest.mark.parametrize(
    "a, b",
    [
        (1, 0),    # Test dividing by zero with positive dividend
        (-1, 0),   # Test dividing by zero with negative dividend
        (0, 0),    # Test dividing zero by zero
    ],
    ids=[
        "divide_positive_dividend_by_zero",
        "divide_negative_dividend_by_zero",
        "divide_zero_by_zero",
    ]
)
def test_division_by_zero(a: Number, b: Number) -> None:
    
    # Use pytest's context manager to check for a ValueError when dividing by zero
    with pytest.raises(ValueError, match="0 cannot be selected as the denominator in division") as excinfo:
        # Attempt to divide 'a' by 'b', which should raise a ValueError
        Operations.division(a, b)
    
    # Assert that the exception message contains the expected error message
    assert "0 cannot be selected as the denominator in division" in str(excinfo.value), \
        f"Expected error message '0 cannot be selected as the denominator in division', but got '{excinfo.value}'"
