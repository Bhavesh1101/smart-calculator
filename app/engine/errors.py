"""Custom exceptions for the calculator engine.

Every error derives from CalculatorError, so the API can catch them all
with one ``except CalculatorError`` and show the message to the user.
"""


class CalculatorError(Exception):
    """Base class for all calculator errors."""


class InvalidInputError(CalculatorError):
    """The input is empty, not text, or too long."""


class InvalidTokenError(CalculatorError):
    """The expression contains a character or number we cannot read."""


class MismatchedParenthesesError(CalculatorError):
    """A parenthesis has no partner."""


class MalformedExpressionError(CalculatorError):
    """The tokens do not form a valid expression (e.g. '3 + * 4')."""


class DivisionByZeroError(CalculatorError):
    """Division by zero (including 0 raised to a negative power)."""


class MathDomainError(CalculatorError):
    """A mathematically undefined or unsupported operation."""
