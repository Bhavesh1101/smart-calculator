"""Thin Flask routes: no calculation logic lives here."""

from flask import Blueprint, jsonify, render_template, request

from app.engine.calculator import calculate
from app.engine.errors import CalculatorError

bp = Blueprint("main", __name__)


@bp.get("/")
def index():
    return render_template("index.html")


@bp.post("/api/calculate")
def api_calculate():
    data = request.get_json(silent=True)
    if not isinstance(data, dict) or not isinstance(data.get("expression"), str):
        return jsonify(error='Send JSON like {"expression": "3+4"}'), 400
    try:
        result = calculate(data["expression"])
    except CalculatorError as exc:
        return jsonify(error=str(exc)), 400
    return jsonify(result=result)
