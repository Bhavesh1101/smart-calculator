# Tokenizer (Page 3)

## Purpose
Turn the raw expression string into a list of **tokens**, the smallest meaningful pieces.

Example: `"12 + 3.5*(2-1)"` becomes
`NUMBER(12) OP(+) NUMBER(3.5) OP(*) LPAREN NUMBER(2) OP(-) NUMBER(1) RPAREN`

## Token types
| Type | Examples |
|---|---|
| NUMBER | `12`, `3.5`, `.5` |
| OPERATOR | `+`, `-`, `*`, `/`, `^`, `neg` (unary minus) |
| LPAREN | `(` |
| RPAREN | `)` |

## Algorithm (scan with an index)
```
tokens = []
i = 0
while i < length of text:
    ch = text[i]
    if ch is a space:            skip it
    elif ch is a digit or ".":   read the whole number, add NUMBER
    elif ch is + - * / ^:        add OPERATOR (decide unary minus, see below)
    elif ch is "(":              add LPAREN
    elif ch is ")":              add RPAREN
    else:                        raise InvalidTokenError
return tokens
```

## Unary minus rule
A `-` is **unary** (negation) when the previous token is nothing (start), an operator, or `(`.
Otherwise it is binary (subtraction).

| Input | Meaning of `-` |
|---|---|
| `-5 + 3` | unary (start) |
| `2 * -3` | unary (after operator) |
| `(-4)` | unary (after paren) |
| `5 - 3` | binary (after a number) |
| `(2)-3` | binary (after a right paren) |

## Errors raised here
- `InvalidTokenError`: a character we do not recognise (`abc`, `$`).
- `InvalidTokenError`: malformed number such as `1.2.3`.

## Edge cases to test
Empty string, spaces only, `1.2.3`, `3 $ 4`, `..5`, very long input.
