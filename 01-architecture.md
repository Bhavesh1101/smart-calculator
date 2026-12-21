# Page 1: Architecture and the Big Picture

## Goal
Understand what the calculator is made of and how data flows through it, before writing any code.

## Core idea: separate the engine from everything else
The calculator **engine** is pure Python. It takes a string and returns a number, or raises a clear error. It knows nothing about Flask, HTML, or buttons.

```
Browser (HTML/CSS/JS)  ->  Flask API (thin layer)  ->  Engine (pure Python)
   display + input          validate, JSON in/out      tokenize -> parse -> evaluate
```

Each layer talks only to its neighbour. Benefits:
- The engine is testable on its own with pytest.
- The web framework can be swapped without touching the logic.
- When a bug appears, the layer boundaries tell you where to look.

## The four-stage pipeline
Example input: `3 + 4 * (2 - 1)`

| Stage | Job | Output |
|---|---|---|
| Validate | Reject empty, too long, or illegal characters | clean string |
| Tokenize | Split text into meaningful pieces | `3 + 4 * ( 2 - 1 )` as tokens |
| Parse | Infix to postfix (shunting-yard) | `3 4 2 1 - * +` |
| Evaluate | Run postfix with a stack | `7` |

## Layer responsibilities
| Layer | Responsibility | Must NOT do |
|---|---|---|
| Frontend | Show display, collect clicks/keys, call API | Calculate anything |
| Flask API | Receive JSON, call engine, return result or error | Contain math logic |
| Engine | All calculation logic | Know about HTTP or HTML |

## Planned folder structure
```
smart-calculator/
  app/
    __init__.py
    routes.py
    engine/
      errors.py
      tokenizer.py
      parser.py
      evaluator.py
      calculator.py
    static/css/style.css
    static/js/app.js
    templates/index.html
  tests/
  docs/
  requirements.txt
  .gitignore
  README.md
```

## Key design decisions
- No `eval()`: we build our own parser so we understand the algorithm and stay safe.
- History lives in the browser (`localStorage`) for v1; the API stays stateless.
- Money-style accuracy uses Python's `decimal.Decimal`, avoiding `0.1 + 0.2 = 0.30000000000000004`.
- Only dependencies: Flask and pytest.

## Key terms
- **Infix**: operator between operands (`3 + 4`).
- **Postfix**: operator after operands (`3 4 +`).
- **Stack**: last-in, first-out list; in Python, a list with `append` and `pop`.
- **Token**: the smallest meaningful unit of an expression (a number, an operator, a parenthesis).

## Exercise
Draw the pipeline for `2 * (3 + 4)` on paper: the token list, then the postfix form.
Expected postfix: `2 3 4 + *`
