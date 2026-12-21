"""Tests for the tokenizer."""

from decimal import Decimal

import pytest

from app.engine.errors import InvalidTokenError
from app.engine.tokenizer import FUNC, LPAREN, NUMBER, OPERATOR, RPAREN, Token, tokenize


def num(text):
    return Token(NUMBER, Decimal(text))


def op(symbol):
    return Token(OPERATOR, symbol)


def test_simple_addition():
    assert tokenize("3+4") == [num("3"), op("+"), num("4")]


def test_spaces_are_ignored():
    assert tokenize(" 3 + 4 ") == tokenize("3+4")


def test_decimal_number():
    assert tokenize("3.5") == [num("3.5")]


def test_leading_dot_number():
    assert tokenize(".5") == [num("0.5")]


def test_multi_digit_number():
    assert tokenize("123") == [num("123")]


def test_unary_minus_at_start():
    assert tokenize("-5") == [op("neg"), num("5")]


def test_binary_minus_after_number():
    assert tokenize("5-3") == [num("5"), op("-"), num("3")]


def test_unary_minus_after_operator():
    assert tokenize("2*-3") == [num("2"), op("*"), op("neg"), num("3")]


def test_unary_minus_after_left_paren():
    assert tokenize("(-4)") == [
        Token(LPAREN, "("),
        op("neg"),
        num("4"),
        Token(RPAREN, ")"),
    ]


def test_binary_minus_after_right_paren():
    assert tokenize("(2)-3")[3] == op("-")


def test_binary_minus_after_percent():
    assert tokenize("50%-3")[2] == op("-")


def test_unary_plus_is_ignored():
    assert tokenize("+5") == [num("5")]
    assert tokenize("2*+3") == tokenize("2*3")


def test_function_token():
    assert tokenize("sqrt(9)")[0] == Token(FUNC, "sqrt")


def test_display_symbols_are_not_accepted_here():
    with pytest.raises(InvalidTokenError):
        tokenize("3×4")


def test_empty_string_gives_no_tokens():
    assert tokenize("") == []


@pytest.mark.parametrize("bad", ["1.2.3", ".", "3 $ 4", "abc", "2 & 3", "sin(1)"])
def test_invalid_input_raises(bad):
    with pytest.raises(InvalidTokenError):
        tokenize(bad)
