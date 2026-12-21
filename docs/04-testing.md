# Testing

| Command | Purpose |
|---|---|
| `pytest` | run the whole suite |
| `pytest -v` | show each test name |
| `pytest tests/test_parser.py` | one file |
| `pytest -k unary` | tests whose name contains "unary" |
| `ruff check .` | lint |
| `black --check .` | formatting check |

Layout: one test file per engine stage (`test_tokenizer`, `test_parser`,
`test_evaluator`), one end-to-end file (`test_calculator`) and one for the Flask
API (`test_api`).

Edge cases covered: empty and whitespace input, over-long input, `1.2.3`,
unknown characters and names, unary minus in every position, right-associative
power, mismatched parentheses, `5 5`, `3+`, `()`, division by zero, `sqrt` of a
negative, huge exponents, big integers, scientific notation, and bad API payloads.

Manual checklist for the browser: every button, keyboard keys (digits, operators,
`Enter`, `Backspace`, `Escape`, `s` for square root), history click and clear,
theme switch, and error messages for `5/0` and `(3+4`.
