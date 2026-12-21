# Contributing

Thanks for your interest in improving Smart Calculator.

## Setup
1. Fork and clone the repository.
2. Create a virtual environment and run `pip install -r requirements-dev.txt`.

## Workflow
1. Create a branch: `git checkout -b feature/short-description`.
2. Make small, focused commits with clear messages (e.g. `feat: add tokenizer`).
3. Add or update tests for every change.
4. Run `pytest`, `ruff check .` and `black .` before pushing.
5. Open a pull request describing what changed and why.

## Rules
- Never use `eval()` or `exec()` for calculation.
- Keep calculation logic inside `app/engine/`; routes stay thin.
- Keep dependencies minimal.
