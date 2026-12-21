"""Tests for the shunting-yard parser."""

import pytest

from app.engine.errors import MalformedExpressionError, MismatchedParenthesesError
from app.engine.parser import to_postfix
from app.engine.tokenizer import tokenize


def postfix(text):
    return [str(token.value) for token in to_postfix(tokenize(text))]


@pytest.mark.parametrize(
    "text, expected",
    [
        ("3+4*2", ["3", "4", "2", "*", "+"]),
        ("(5+6)*2", ["5", "6", "+", "2", "*"]),
        ("5+6*2", ["5", "6", "2", "*", "+"]),
        ("10-4-3", ["10", "4", "-", "3", "-"]),  # left associative
        ("2^3^2", ["2", "3", "2", "^", "^"]),  # right associative
        ("-2^2", ["2", "2", "^", "neg"]),  # power binds tighter than negation
        ("2^-3", ["2", "3", "neg", "^"]),
        ("2*-3", ["2", "3", "neg", "*"]),
        ("sqrt(9)+1", ["9", "sqrt", "1", "+"]),
        ("50%+1", ["50", "%", "1", "+"]),
        ("2*(3+4)", ["2", "3", "4", "+", "*"]),
        ("((1))", ["1"]),
    ],
)
def test_postfix_order(text, expected):
    assert postfix(text) == expected


@pytest.mark.parametrize("text", ["(3+4", "((1)", "3+4)", ")("])
def test_mismatched_parentheses(text):
    with pytest.raises(MismatchedParenthesesError):
        to_postfix(tokenize(text))


@pytest.mark.parametrize("text", ["sqrt", "sqrt 4", "sqrt+1"])
def test_function_needs_parenthesis(text):
    with pytest.raises(MalformedExpressionError):
        to_postfix(tokenize(text))
