# Review guide: study the project page by page

Read the code, run the tests for that page, then try the "break it" step.
Run everything from the project root with the virtual environment active.

| Page | Read | Run | Break it |
|---|---|---|---|
| 1 | `docs/01-architecture.md` | nothing | draw the pipeline for `2*(3+4)` |
| 2 | `.gitignore`, `README.md`, `requirements*.txt` | `pytest` | delete `.venv` and rebuild it |
| 3 | `app/engine/errors.py`, `tokenizer.py` | `pytest tests/test_tokenizer.py -v` | change the unary-minus rule; see which tests fail |
| 4 | `app/engine/parser.py` | `pytest tests/test_parser.py -v` | make `^` left associative; watch `2^3^2` fail |
| 5 | `app/engine/evaluator.py` | `pytest tests/test_evaluator.py -v` | swap `left`/`right` in subtraction |
| 6 | `app/engine/calculator.py` | `pytest tests/test_calculator.py -v` | change `prec=15` in `format_result` |
| 7 | `app/__init__.py`, `app/routes.py` | `pytest tests/test_api.py -v` | return 200 for errors; see which tests fail |
| 8 | `templates/index.html`, `static/css/style.css` | `flask --app app run --debug` | resize the browser window to phone width |
| 9 | `static/js/app.js` | use the keyboard and history in the browser | clear `localStorage` in DevTools |
| 10 | `pyproject.toml` | `ruff check .` and `black --check .` | add an unused import |

Try the engine by hand in a Python shell:

```python
from app.engine.tokenizer import tokenize
from app.engine.parser import to_postfix
from app.engine.calculator import calculate

tokenize("2*-3")
[t.value for t in to_postfix(tokenize("3+4*2"))]
calculate("(3+4)*2")
```
