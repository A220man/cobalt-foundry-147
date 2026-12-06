from app.main import app, validate_shots
from fastapi.testclient import TestClient

def test_health():
    client = TestClient(app)
    resp = client.get('/api/health')
    assert resp.status_code == 200

def test_shots_schema():
    """Validate that all SHOTS entries conform to the expected schema.
    
    This regression test ensures shot data consistency for the Remotion
    video skill pipeline. It verifies that every shot entry has the
    required fields (id, title, duration, transition, theme) with
    correct types.
    """
    validate_shots()

def test_shots_boundary_validation():
    """Ensure shot data passes boundary validation (duration > 0, non-empty transition/theme).

    This regression test catches invalid shot data before it reaches the Remotion
    video skill pipeline, where zero or negative durations and empty transition/theme
    values would cause rendering failures.
    """
    from app.main import SHOTS, validate_shots
    from fastapi.testclient import TestClient

    # Validate all SHOTS entries pass boundary checks
    validate_shots()

    # Via the API
    client = TestClient(app)
    r = client.get('/api/shots')
    assert r.status_code == 200
    data = r.json()
    assert len(data) == 6

    for shot in data:
        assert shot["duration"] > 0, f"Shot {shot['id']} has non-positive duration"
        assert shot["transition"], f"Shot {shot['id']} has empty transition"
        assert shot["theme"], f"Shot {shot['id']} has empty theme"
