"""Tests for the Flask API and page."""

import pytest

from app import create_app


@pytest.fixture()
def client():
    app = create_app()
    app.config["TESTING"] = True
    return app.test_client()


def post(client, payload):
    return client.post("/api/calculate", json=payload)


def test_home_page_loads(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Smart Calculator" in response.data


def test_calculate_success(client):
    response = post(client, {"expression": "3+4*2"})
    assert response.status_code == 200
    assert response.get_json() == {"result": "11"}


def test_division_by_zero_returns_400(client):
    response = post(client, {"expression": "5/0"})
    assert response.status_code == 400
    assert "zero" in response.get_json()["error"].lower()


def test_malformed_expression_returns_400(client):
    response = post(client, {"expression": "3+*4"})
    assert response.status_code == 400
    assert "error" in response.get_json()


def test_missing_expression_key(client):
    assert post(client, {"wrong": "1+1"}).status_code == 400


def test_non_string_expression(client):
    assert post(client, {"expression": 123}).status_code == 400


def test_non_json_body(client):
    response = client.post("/api/calculate", data="1+1", content_type="text/plain")
    assert response.status_code == 400


def test_get_not_allowed_on_api(client):
    assert client.get("/api/calculate").status_code == 405
