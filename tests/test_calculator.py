"""End-to-end tests for calculate(): text in, text out."""

import pytest

from app.engine.calculator import calculate
from app.engine.errors import (
    CalculatorError,
    DivisionByZeroError,
    InvalidInputError,
    InvalidTokenError,
    MalformedExpressionError,
    MathDomainError,
    MismatchedParenthesesError,
)


@pytest.mark.parametrize(
    "text, expected",
    [
        ("3+4*2", "11"),
        ("(3+4)*2", "14"),
        ("2^3^2", "512"),
        ("10-4-3", "3"),
        ("100/8", "12.5"),
        ("0.1+0.2", "0.3"),
        ("-5+3", "-2"),
        ("2*-3", "-6"),
        ("5--3", "8"),
        ("-2^2", "-4"),
        ("2^-1", "0.5"),
        ("9^0.5", "3"),
        ("50%", "0.5"),
        ("200*10%", "20"),
        ("sqrt(16)", "4"),
        ("sqrt(2)", "1.4142135623731"),
        ("1/3", "0.333333333333333"),
        ("1/(4)", "0.25"),
        ("((2+3))*2", "10"),
        ("  7 / 2  ", "3.5"),
        ("3×4", "12"),
        ("8÷2", "4"),
        ("1000000*1000000", "1000000000000"),
        ("12345678901234567890*10", "123456789012345678900"),
        ("10^30", "1E+30"),
        ("0.000001", "0.000001"),
        ("5-5", "0"),
    ],
)
def test_calculate(text, expected):
    assert calculate(text) == expected


@pytest.mark.parametrize(
    "text, error",
    [
        ("5/0", DivisionByZeroError),
        ("0/0", DivisionByZeroError),
        ("1/(1-1)", DivisionByZeroError),
        ("(3+4", MismatchedParenthesesError),
        ("3+4)", MismatchedParenthesesError),
        ("3+*4", MalformedExpressionError),
        ("3+", MalformedExpressionError),
        ("5 5", MalformedExpressionError),
        ("()", MalformedExpressionError),
        ("abc", InvalidTokenError),
        ("1.2.3", InvalidTokenError),
        ("3 $ 4", InvalidTokenError),
        ("", InvalidInputError),
        ("   ", InvalidInputError),
        ("1" * 201, InvalidInputError),
        ("sqrt(-4)", MathDomainError),
        ("2^10000", MathDomainError),
    ],
)
def test_errors(text, error):
    with pytest.raises(error):
        calculate(text)


def test_non_string_input():
    with pytest.raises(InvalidInputError):
        calculate(None)


def test_all_errors_share_a_base_class():
    with pytest.raises(CalculatorError):
        calculate("5/0")
