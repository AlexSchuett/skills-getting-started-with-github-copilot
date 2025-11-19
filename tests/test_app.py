import pytest
from fastapi.testclient import TestClient
from src.app import app

client = TestClient(app)

def test_get_activities():
    response = client.get("/activities")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, dict)
    assert len(data) > 0

def test_signup_and_unregister():
    # Wähle eine Aktivität und einen Test-Teilnehmer
    activity = list(client.get("/activities").json().keys())[0]
    email = "testuser@mergington.edu"

    # Stelle sicher, dass der Teilnehmer nicht registriert ist
    client.delete(f"/activities/{activity}/unregister?email={email}")

    # Registriere den Teilnehmer
    resp_signup = client.post(f"/activities/{activity}/signup?email={email}")
    assert resp_signup.status_code == 200
    assert "Signed up" in resp_signup.json()["message"]

    # Erneute Registrierung sollte fehlschlagen
    resp_signup2 = client.post(f"/activities/{activity}/signup?email={email}")
    assert resp_signup2.status_code == 400

    # Teilnehmer abmelden
    resp_unreg = client.delete(f"/activities/{activity}/unregister?email={email}")
    assert resp_unreg.status_code == 200
    assert "Unregistered" in resp_unreg.json()["message"]

    # Erneutes Abmelden sollte fehlschlagen
    resp_unreg2 = client.delete(f"/activities/{activity}/unregister?email={email}")
    assert resp_unreg2.status_code == 400
