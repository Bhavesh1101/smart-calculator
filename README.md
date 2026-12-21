# Smart Calculator

A calculator web app built in Python (Flask) with a hand-written expression
parser: no `eval()`. Built as a learning project to practise algorithms,
testing, and clean software structure.

> Status: feature complete. 118 automated tests pass.

## Features (planned)
- [x] Basic operations: + - * /
- [x] Percentage, square, square root, power, reciprocal
- [x] Parentheses and operator precedence (BODMAS)
- [x] Decimals, negative numbers, large numbers
- [x] Clear, delete last character, reset
- [x] Calculation history
- [x] Keyboard input
- [x] Error handling (division by zero, invalid or malformed input)
- [x] Dark / light theme
- [x] Responsive UI (mobile, tablet, laptop, desktop)

## How it works
Expression -> validate -> tokenize -> shunting-yard (infix to postfix) -> stack evaluation.
See [docs/](docs/) for the architecture and algorithms, and
[docs/00-review-guide.md](docs/00-review-guide.md) for a page-by-page study path.

## Installation
```bash
git clone <your-repo-url>
cd smart-calculator
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# Mac/Linux:          source .venv/bin/activate
pip install -r requirements-dev.txt
```

## Usage
```bash
flask --app app run --debug
```
Then open http://127.0.0.1:5000

## Running tests
```bash
pytest
ruff check .
black --check .
```

## Keyboard shortcuts
Digits and `+ - * / ^ ( ) . %`, `x` for multiply, `s` for square root, `Enter` or `=` to calculate, `Backspace` to delete, `Escape` to clear.

## Project structure
```
app/
  engine/        # pure Python calculator logic (no web code)
  static/        # CSS and JavaScript
  templates/     # HTML
  routes.py      # thin Flask API
tests/           # pytest suite
docs/            # architecture, algorithms, API, testing, responsive design
```

## Screenshots
_Add screenshots here once the UI is built._

## License
MIT. See [LICENSE](LICENSE).
