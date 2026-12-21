"""Stage 3: shunting-yard algorithm, infix tokens to postfix tokens.

Postfix has no parentheses and no precedence rules left to apply, so the
evaluator can run it with a simple stack.
"""

from app.engine.errors import MalformedExpressionError, MismatchedParenthesesError
from app.engine.tokenizer import FUNC, LPAREN, NUMBER, OPERATOR, RPAREN, Token

PRECEDENCE = {"+": 1, "-": 1, "*": 2, "/": 2, "neg": 3, "^": 4}
RIGHT_ASSOCIATIVE = {"^", "neg"}


def _should_pop(top: str, current: str) -> bool:
    """Should the operator on the stack leave before `current` is pushed?"""
    if PRECEDENCE[top] > PRECEDENCE[current]:
        return True
    return PRECEDENCE[top] == PRECEDENCE[current] and current not in RIGHT_ASSOCIATIVE


def to_postfix(tokens: list[Token]) -> list[Token]:
    """Convert infix tokens to postfix (reverse Polish) order."""
    output: list[Token] = []
    stack: list[Token] = []

    for index, token in enumerate(tokens):
        if token.type == NUMBER:
            output.append(token)

        elif token.type == FUNC:
            next_token = tokens[index + 1] if index + 1 < len(tokens) else None
            if next_token is None or next_token.type != LPAREN:
                raise MalformedExpressionError(
                    f"'{token.value}' must be followed by '('"
                )
            stack.append(token)

        elif token.type == OPERATOR:
            op = token.value
            if op == "%":  # postfix: applies to the value just written
                output.append(token)
            elif op == "neg":  # prefix: nothing to its left, so never pops
                stack.append(token)
            else:
                while stack and stack[-1].type == OPERATOR:
                    if not _should_pop(stack[-1].value, op):
                        break
                    output.append(stack.pop())
                stack.append(token)

        elif token.type == LPAREN:
            stack.append(token)

        elif token.type == RPAREN:
            while stack and stack[-1].type != LPAREN:
                output.append(stack.pop())
            if not stack:
                raise MismatchedParenthesesError("Closing ')' has no matching '('")
            stack.pop()  # discard the '('
            if stack and stack[-1].type == FUNC:
                output.append(stack.pop())

    while stack:
        top = stack.pop()
        if top.type == LPAREN:
            raise MismatchedParenthesesError("Opening '(' is never closed")
        output.append(top)
    return output
