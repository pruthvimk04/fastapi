import pytest
from fastapi.testclient import TestClient

from .main import app

client = TestClient(app)


def test_get_greeting():
    response = client.get("/greet/World")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello, World!"}


def test_get_greeting_with_different_name():
    response = client.get("/greet/Pruthvi")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello, Pruthvi!"}