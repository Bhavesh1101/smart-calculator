"""Tests for the postfix evaluator."""

from decimal import Decimal

import pytest

from app.engine.errors import (
    DivisionByZeroError,
    MalformedExpressionError,
    MathDomainError,
)
from app.engine.evaluator import evaluate
from app.engine.parser import to_postfix
from app.engine.tokenizer import tokenize


def run(text):
    return evaluate(to_postfix(tokenize(text)))


@pytest.mark.parametrize(
    "text, expected",
    [
        ("3+4", "7"),
        ("10-4", "6"),
        ("6*7", "42"),
        ("8/2", "4"),
        ("3+4*2", "11"),
        ("(3+4)*2", "14"),
        ("2^10", "1024"),
        ("2^3^2", "512"),
        ("10-4-3", "3"),  # operand order: left - right
        ("100/10/5", "2"),
        ("-5+3", "-2"),
        ("0.1+0.2", "0.3"),  # Decimal avoids float error
        ("50%", "0.5"),
        ("sqrt(16)", "4"),
    ],
)
def test_evaluation(text, expected):
    assert run(text) == Decimal(expected)


def test_division_by_zero():
    with pytest.raises(DivisionByZeroError):
        run("5/0")


def test_zero_to_negative_power():
    with pytest.raises(DivisionByZeroError):
        run("0^-1")


def test_sqrt_of_negative():
    with pytest.raises(MathDomainError):
        run("sqrt(-4)")


def test_fractional_power_of_negative():
    with pytest.raises(MathDomainError):
        run("(-8)^0.5")


def test_huge_exponent_rejected():
    with pytest.raises(MathDomainError):
        run("2^10000")


@pytest.mark.parametrize("text", ["5 5", "3+", "()", "3+*4", "2(3)"])
def test_malformed_expressions(text):
    with pytest.raises(MalformedExpressionError):
        run(text)
