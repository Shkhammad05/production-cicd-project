def test_health_check(client):
    """Asserts that the critical cloud telemetry infrastructure probe responds accurately."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy", "engine": "operational"}

def test_create_item(client):
    """Verifies resource allocation mutations execute cleanly with validation rules applied."""
    payload = {"title": "DevOps Pipeline Automation Tool", "description": "Production-grade framework"}
    response = client.post("/api/v1/items/", json=payload)
    
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == payload["title"]
    assert data["description"] == payload["description"]
    assert "id" in data
    assert data["is_active"] is True

def test_read_single_item(client):
    """Verifies structural record indexing parameters parse data entities correctly."""
    # Step 1: Push a record into the isolated database session
    setup_payload = {"title": "SRE Monitoring Dashboard", "description": "Grafana stack metrics"}
    create_res = client.post("/api/v1/items/", json=setup_payload)
    item_id = create_res.json()["id"]

    # Step 2: Query the record back out using its assigned ID
    response = client.get(f"/api/v1/items/{item_id}")
    assert response.status_code == 200
    assert response.json()["title"] == setup_payload["title"]

def test_read_missing_item_error(client):
    """Guarantees that requesting a non-existent identifier returns a standard HTTP 404."""
    response = client.get("/api/v1/items/99999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Requested Item context not found"

def test_modify_existing_item(client):
    """Validates endpoint state mutations update structural tracking components cleanly."""
    create_res = client.post("/api/v1/items/", json={"title": "Old Tool Config"})
    item_id = create_res.json()["id"]

    update_payload = {"title": "New Optimized Container Config", "is_active": False}
    response = client.put(f"/api/v1/items/{item_id}", json=update_payload)
    
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == update_payload["title"]
    assert data["is_active"] is False

def test_purge_item_record(client):
    """Ensures targeted deletion parameters completely remove records from persistence tables."""
    create_res = client.post("/api/v1/items/", json={"title": "Ephemeral Artifact Data"})
    item_id = create_res.json()["id"]

    # Delete the record
    delete_res = client.delete(f"/api/v1/items/{item_id}")
    assert delete_res.status_code == 204

    # Assert it no longer exists
    get_res = client.get(f"/api/v1/items/{item_id}")
    assert get_res.status_code == 404