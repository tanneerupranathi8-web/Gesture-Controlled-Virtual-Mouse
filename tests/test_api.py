from unittest.mock import patch

from app.main import app


def test_home_page_renders():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert b"Gesture Controlled Virtual Mouse" in response.data


def test_gesture_requires_start():
    client = app.test_client()
    response = client.post("/api/gesture", json={"gesture": "MOVE", "x": 0.5, "y": 0.5})
    assert response.status_code == 409


def test_start_and_move_gesture():
    client = app.test_client()
    with patch("app.main.mouse.move_cursor") as move:
        assert client.post("/api/start").status_code == 200
        response = client.post("/api/gesture", json={"gesture": "MOVE", "x": 0.5, "y": 0.5})
        assert response.status_code == 200
        move.assert_called_once_with(0.5, 0.5)
        assert client.post("/api/stop").status_code == 200


def test_invalid_coordinates_are_rejected():
    client = app.test_client()
    client.post("/api/start")
    response = client.post("/api/gesture", json={"gesture": "MOVE", "x": "bad", "y": 0.5})
    assert response.status_code == 400
    client.post("/api/stop")
