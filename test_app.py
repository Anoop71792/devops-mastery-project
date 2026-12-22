from app import app


def test_home_returns_welcome_message():
    resp = app.test_client().get("/")
    assert resp.status_code == 200
    assert b"Welcome" in resp.data
    assert b"Anoop H" in resp.data


def test_health_endpoint_returns_up():
    resp = app.test_client().get("/health")
    assert resp.status_code == 200
    assert resp.get_json() == {"status": "UP"}
def test_about_endpoint_returns_owner():
    resp = app.test_client().get("/about")
    assert resp.status_code == 200
    assert resp.get_json()["owner"] == "Anoop H"
