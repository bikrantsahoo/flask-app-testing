import requests
from unittest.mock import Mock
from app.main import app


def test_health_endpoint():
    client = app.test_client()
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json == {"status": "healthy"}


def test_get_user_gists(monkeypatch):
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = [
        {
            "id": "123",
            "description": "Test gist",
            "html_url": "https://gist.github.com/123",
            "files": {"test.py": {}}
        }
    ]

    monkeypatch.setattr(
        requests,
        "get",
        lambda *args, **kwargs: mock_response
    )

    client = app.test_client()
    response = client.get("/octocat")

    assert response.status_code == 200
    assert response.json["total_gists"] == 1
    assert response.json["gists"][0]["id"] == "123"


def test_github_user_not_found(monkeypatch):
    mock_response = Mock()
    mock_response.status_code = 404

    monkeypatch.setattr(
        requests,
        "get",
        lambda *args, **kwargs: mock_response
    )

    client = app.test_client()
    response = client.get("/unknown-user")

    assert response.status_code == 404


def test_github_api_timeout(monkeypatch):
    def mock_get(*args, **kwargs):
        raise requests.exceptions.Timeout()

    monkeypatch.setattr(requests, "get", mock_get)

    client = app.test_client()
    response = client.get("/octocat")

    assert response.status_code == 504
