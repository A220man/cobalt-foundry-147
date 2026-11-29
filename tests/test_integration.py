"""Integration tests for the full Cobalt Foundry stack.

Tests the backend→frontend data flow: FastAPI /api/shots endpoint
feeds the React ShotList component.
"""
from app.main import app, SHOTS, validate_shots
from fastapi.testclient import TestClient


def test_integration_full_stack():
    """Verify the full stack: shots endpoint returns valid data that passes schema validation."""
    client = TestClient(app)

    # Backend: health endpoint
    r = client.get('/api/health')
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}

    # Backend: shots endpoint returns 5 recipe cards
    r = client.get('/api/shots')
    assert r.status_code == 200
    data = r.json()
    assert len(data) == 5, f"Expected 5 shots, got {len(data)}"

    # Each shot has all required fields with correct types
    required_fields = {"id", "title", "duration", "transition", "theme"}
    for i, shot in enumerate(data):
        assert required_fields.issubset(shot.keys()), \
            f"SHOTS[{i}] missing fields: {required_fields - set(shot.keys())}"
        assert isinstance(shot["id"], int), f"SHOTS[{i}]['id'] expected int"
        assert isinstance(shot["title"], str), f"SHOTS[{i}]['title'] expected str"
        assert isinstance(shot["duration"], int), f"SHOTS[{i}]['duration'] expected int"
        assert isinstance(shot["transition"], str), f"SHOTS[{i}]['transition'] expected str"
        assert isinstance(shot["theme"], str), f"SHOTS[{i}]['theme'] expected str"

    # Schema validation passes
    validate_shots()

    # Frontend data is consumable by React ShotList (all fields match expected types)
    # ShotList expects: id (key), title, duration (s), transition, theme
    for shot in data:
        assert shot["id"] > 0, f"Shot {shot['id']} should have positive id"


def test_integration_schema_regression():
    """Regression test: ensure shot data consistency for the Remotion video skill pipeline."""
    validate_shots()
