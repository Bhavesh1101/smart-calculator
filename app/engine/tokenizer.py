"""Stage 2: turn an expression string into a list of tokens.

Example: "12 + 3.5*(2-1)" becomes
NUMBER(12) OP(+) NUMBER(3.5) OP(*) LPAREN NUMBER(2) OP(-) NUMBER(1) RPAREN
"""

from decimal import Decimal
from typing import NamedTuple

from app.engine.errors import InvalidTokenError

NUMBER = "NUMBER"
OPERATOR = "OPERATOR"
FUNC = "FUNC"
LPAREN = "LPAREN"
RPAREN = "RPAREN"

DIGITS = "0123456789"
FUNCTIONS = {"sqrt"}


class Token(NamedTuple):
    """A single piece of an expression."""

    type: str
    value: object


def _is_unary_position(tokens: list[Token]) -> bool:
    """True if a +/- here is a sign (start, after an operator, or after '(').

    A '%' is a postfix operator, so a '-' after it is subtraction: 50% - 3.
    """
    if not tokens:
        return True
    previous = tokens[-1]
    if previous.type == LPAREN:
        return True
    return previous.type == OPERATOR and previous.value != "%"


def _read_number(text: str, start: int) -> tuple[Decimal, int]:
    """Read a number starting at `start`; return (value, index after it)."""
    end = start
    while end < len(text) and (text[end] in DIGITS or text[end] == "."):
        end += 1
    raw = text[start:end]
    if raw.count(".") > 1 or raw == ".":
        raise InvalidTokenError(f"Invalid number: '{raw}'")
    return Decimal(raw), end


def _read_word(text: str, start: int) -> tuple[str, int]:
    """Read a run of letters (a function name) starting at `start`."""
    end = start
    while end < len(text) and text[end].isalpha():
        end += 1
    return text[start:end].lower(), end


def tokenize(text: str) -> list[Token]:
    """Split `text` into tokens, or raise InvalidTokenError."""
    tokens: list[Token] = []
    i = 0
    while i < len(text):
        ch = text[i]

        if ch.isspace():
            i += 1
        elif ch in DIGITS or ch == ".":
            value, i = _read_number(text, i)
            tokens.append(Token(NUMBER, value))
        elif ch.isalpha():
            word, i = _read_word(text, i)
            if word not in FUNCTIONS:
                raise InvalidTokenError(f"Unknown name: '{word}'")
            tokens.append(Token(FUNC, word))
        elif ch == "-":
            unary = _is_unary_position(tokens)
            tokens.append(Token(OPERATOR, "neg" if unary else "-"))
            i += 1
        elif ch == "+":
            if not _is_unary_position(tokens):  # a unary plus is ignored
                tokens.append(Token(OPERATOR, "+"))
            i += 1
        elif ch in "*/^%":
            tokens.append(Token(OPERATOR, ch))
            i += 1
        elif ch == "(":
            tokens.append(Token(LPAREN, ch))
            i += 1
        elif ch == ")":
            tokens.append(Token(RPAREN, ch))
            i += 1
        else:
            raise InvalidTokenError(f"Unexpected character: '{ch}'")
    return tokens
