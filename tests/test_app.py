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

def test_shots_count():
    """Test that /api/shots/count returns the correct count."""
    client = TestClient(app)
    resp = client.get('/api/shots/count')
    assert resp.status_code == 200
    assert resp.json() == {"count": 5}

def test_shot_detail():
    """Test that /api/shots/{id} returns the correct shot and 404 for unknown."""
    client = TestClient(app)
    resp = client.get('/api/shots/1')
    assert resp.status_code == 200
    data = resp.json()
    assert data['id'] == 1
    assert data['title'] == 'Opening Title'

    resp404 = client.get('/api/shots/999')
    assert resp404.status_code == 404

def test_shots_themes():
    """Test that /api/shots/themes returns the unique themes."""
    client = TestClient(app)
    resp = client.get('/api/shots/themes')
    assert resp.status_code == 200
    data = resp.json()
    assert "themes" in data
    assert len(data["themes"]) == 5  # 5 unique themes
    assert "brand-ink-open" in data["themes"]
    assert "depth-layer-moves" in data["themes"]
