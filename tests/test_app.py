import pytest
from fastapi.testclient import TestClient

from app.grades import grade_for, percentage
from app.main import app

client = TestClient(app)


def test_percentage():
    assert percentage(45, 50) == 90.0


@pytest.mark.parametrize("percent,grade", [
    (80, "A+"), (70, "A"), (60, "B"), (50, "C"), (40, "D"), (39, "F"),
])
def test_grade_boundaries(percent, grade):
    assert grade_for(percent) == grade


def test_invalid_marks():
    with pytest.raises(ValueError):
        percentage(110, 100)


def test_home_and_health():
    assert client.get("/").status_code == 200
    assert client.get("/health").json() == {"status": "ok"}


def test_calculate_api():
    body = {"subjects": [{"name": "Python", "obtained": 90, "total": 100}]}
    response = client.post("/api/calculate", json=body)
    assert response.status_code == 200
    assert response.json()["grade"] == "A+"


def test_calculate_api_rejects_bad_marks():
    body = {"subjects": [{"name": "Python", "obtained": -1, "total": 100}]}
    assert client.post("/api/calculate", json=body).status_code == 400
