# Algorithms

Pipeline: validate -> tokenize -> shunting-yard -> postfix evaluation -> format.

## 1. Validation and sanitisation (`calculator._sanitize`)
- Input must be text, not empty after trimming, and at most 200 characters.
- Display symbols are normalised: `×` -> `*`, `÷` -> `/`, `−` -> `-`.
- No `eval()` anywhere. Only characters the tokenizer knows are accepted.

## 2. Tokenizer (`tokenizer.tokenize`)
Scans left to right with an index. Numbers are read greedily (digits and one `.`),
words are matched against known functions (`sqrt`), and everything else is a single
character token. Unknown characters raise `InvalidTokenError`.

Unary minus rule: a `-` is a sign (`neg`) at the start, after an operator, or after `(`.
After a number, `)` or `%` it is subtraction. A unary `+` is ignored.

## 3. Shunting-yard (`parser.to_postfix`)
Uses an output list and an operator stack.

| Operator | Precedence | Associativity |
|---|---|---|
| `+` `-` | 1 | left |
| `*` `/` | 2 | left |
| `neg` | 3 | right (prefix) |
| `^` | 4 | right |
| `%` | postfix: goes straight to the output | |

Rules:
1. Number: output.
2. Binary operator `o1`: pop operators from the stack to the output while the top
   has higher precedence, or equal precedence and `o1` is left associative. Push `o1`.
3. `neg` is prefix, so it never pops anything; it is simply pushed.
4. `(`: push. `)`: pop to the output until `(`; discard it. If a function name is on
   top, pop it too. No `(` found: `MismatchedParenthesesError`.
5. End: pop everything. A leftover `(` is an error.

Example: `3+4*(2-1)` -> `3 4 2 1 - * +`.
Because `^` outranks `neg`, `-2^2` is `-(2^2) = -4`.

## 4. Postfix evaluation (`evaluator.evaluate`)
A stack of `Decimal` values. A number is pushed. A unary operator pops one value.
A binary operator pops the RIGHT operand first, then the left, and pushes the result.
At the end exactly one value must remain, otherwise `MalformedExpressionError`
(this catches `5 5`, `3+`, `()` and `3+*4`).

Decimal arithmetic avoids float noise: `0.1 + 0.2 = 0.3`.

## 5. Special cases
| Case | Behaviour |
|---|---|
| Division by zero, `0^-1` | `DivisionByZeroError` |
| `sqrt` of a negative, negative base with fractional exponent | `MathDomainError` |
| Exponent larger than 1000 | `MathDomainError` (stops runaway calculations) |
| `x%` | `x / 100`, so `200*10%` = 20 (not the phone-calculator style `200+10%`) |
| `0^0` | 1 (same as Python) |
| Overflow and invalid operations | `CalculatorError("Result is out of range")` |

## 6. Output formatting (`calculator.format_result`)
Whole numbers below 28 digits print exactly. Other values are rounded to 15
significant digits and trailing zeros are removed. Very large or tiny values use
scientific notation (`1E+30`).
