from fastapi.testclient import TestClient


def test_health_check_returns_ok(client: TestClient) -> None:
    # Act: send the HTTP request
    response = client.get("/health")

    # Assert: verify HTTP status AND payload contract
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert "service" in body
    assert "env" in body


def test_list_tasks_v1_returns_empty_list(client: TestClient) -> None:
    response = client.get("/api/v1/tasks")

    assert response.status_code == 200
    assert response.json() == []


def test_unknown_route_returns_404(client: TestClient) -> None:
    response = client.get("/api/v1/does-not-exist")

    assert response.status_code == 404
