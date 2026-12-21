"""Stage 4: evaluate postfix tokens with a stack."""

from decimal import Decimal, DivisionByZero, InvalidOperation, Overflow, localcontext

from app.engine.errors import (
    CalculatorError,
    DivisionByZeroError,
    MalformedExpressionError,
    MathDomainError,
)
from app.engine.tokenizer import FUNC, NUMBER, OPERATOR, Token

UNARY = {"neg", "%", "sqrt"}
BINARY = {"+", "-", "*", "/", "^"}
MAX_EXPONENT = 1000


def _pop(stack: list[Decimal]) -> Decimal:
    if not stack:
        raise MalformedExpressionError("Incomplete expression")
    return stack.pop()


def _power(base: Decimal, exponent: Decimal) -> Decimal:
    if exponent == 0:
        return Decimal(1)
    if exponent == exponent.to_integral_value():
        if abs(exponent) > MAX_EXPONENT:
            raise MathDomainError("Exponent is too large")
        if base == 0 and exponent < 0:
            raise DivisionByZeroError("Cannot divide by zero")
        return base ** int(exponent)
    if base < 0:
        raise MathDomainError("Cannot raise a negative number to a fractional power")
    if base == 0:
        if exponent < 0:
            raise DivisionByZeroError("Cannot divide by zero")
        return Decimal(0)
    return base**exponent


def _apply_unary(op: str, a: Decimal) -> Decimal:
    if op == "neg":
        return -a
    if op == "%":
        return a / Decimal(100)
    if a < 0:  # sqrt
        raise MathDomainError("Cannot take the square root of a negative number")
    return a.sqrt()


def _apply_binary(op: str, a: Decimal, b: Decimal) -> Decimal:
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        if b == 0:
            raise DivisionByZeroError("Cannot divide by zero")
        return a / b
    return _power(a, b)


def evaluate(postfix: list[Token]) -> Decimal:
    """Run a postfix token list and return the result."""
    stack: list[Decimal] = []
    with localcontext() as context:
        context.prec = 28
        try:
            for token in postfix:
                if token.type == NUMBER:
                    stack.append(token.value)
                elif token.type in (OPERATOR, FUNC) and token.value in UNARY:
                    stack.append(_apply_unary(token.value, _pop(stack)))
                elif token.type == OPERATOR and token.value in BINARY:
                    right = _pop(stack)  # first pop is the RIGHT operand
                    left = _pop(stack)
                    stack.append(_apply_binary(token.value, left, right))
                else:
                    raise MalformedExpressionError(f"Unexpected token: {token.value}")
        except (InvalidOperation, Overflow, DivisionByZero) as exc:
            raise CalculatorError("Result is out of range") from exc

    if len(stack) != 1:
        raise MalformedExpressionError("Malformed expression")
    return stack[0]
