"""Public entry point: calculate(expression) -> text result.

Pipeline: validate -> tokenize -> to_postfix -> evaluate -> format.
"""

from decimal import Context, Decimal

from app.engine.errors import InvalidInputError
from app.engine.evaluator import evaluate
from app.engine.parser import to_postfix
from app.engine.tokenizer import tokenize

MAX_LENGTH = 200
_SYMBOLS = {"×": "*", "÷": "/", "−": "-"}


def _sanitize(expression: object) -> str:
    """Validate the raw input and normalise display symbols."""
    if not isinstance(expression, str):
        raise InvalidInputError("Expression must be text")
    for symbol, plain in _SYMBOLS.items():
        expression = expression.replace(symbol, plain)
    expression = expression.strip()
    if not expression:
        raise InvalidInputError("Expression is empty")
    if len(expression) > MAX_LENGTH:
        raise InvalidInputError(f"Expression is longer than {MAX_LENGTH} characters")
    return expression


def format_result(value: Decimal) -> str:
    """Turn a Decimal into a clean string (no float noise, no trailing zeros)."""
    if value == 0:
        return "0"
    if value == value.to_integral_value() and value.adjusted() < 28:
        return str(int(value))
    rounded = Context(prec=15).create_decimal(value).normalize()
    if -7 <= rounded.adjusted() < 21:
        return format(rounded, "f")
    return format(rounded, "E")


def calculate(expression: str) -> str:
    """Evaluate an expression and return the result as a string."""
    text = _sanitize(expression)
    postfix = to_postfix(tokenize(text))
    return format_result(evaluate(postfix))
