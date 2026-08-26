def test_root(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Learning Roadmap API is running"
    }


def test_create_roadmap(client):
    roadmap = {
        "title": "Learn Python Testing",
        "description": "Learn pytest and API testing",
        "status": "in_progress",
        "priority": "high"
    }

    response = client.post(
        "/roadmaps",
        json=roadmap
    )

    assert response.status_code == 200

    data = response.json()

    assert data["title"] == "Learn Python Testing"
    assert data["description"] == "Learn pytest and API testing"
    assert data["status"] == "in_progress"
    assert data["priority"] == "high"
    assert "id" in data


def test_get_roadmaps(client):
    response = client.get("/roadmaps")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_roadmap(client):
    create_data = {
        "title": "Learn FastAPI",
        "description": "Build REST APIs",
        "status": "in_progress",
        "priority": "high"
    }

    create_response = client.post(
        "/roadmaps",
        json=create_data
    )

    assert create_response.status_code == 200

    roadmap_id = create_response.json()["id"]

    response = client.get(
        f"/roadmaps/{roadmap_id}"
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == roadmap_id
    assert data["title"] == "Learn FastAPI"


def test_get_nonexistent_roadmap(client):
    response = client.get("/roadmaps/99999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Roadmap item not found"


def test_update_roadmap(client):
    create_data = {
        "title": "Learn FastAPI",
        "description": "Build REST APIs",
        "status": "in_progress",
        "priority": "high"
    }

    create_response = client.post(
        "/roadmaps",
        json=create_data
    )

    roadmap_id = create_response.json()["id"]

    update_data = {
        "status": "completed"
    }

    response = client.put(
        f"/roadmaps/{roadmap_id}",
        json=update_data
    )

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "completed"


def test_delete_roadmap(client):
    create_data = {
        "title": "Learn Docker",
        "description": "Learn Docker basics",
        "status": "not_started",
        "priority": "medium"
    }

    create_response = client.post(
        "/roadmaps",
        json=create_data
    )

    roadmap_id = create_response.json()["id"]

    response = client.delete(
        f"/roadmaps/{roadmap_id}"
    )

    assert response.status_code == 200

    assert response.json() == {
        "message": "Roadmap item deleted successfully"
    }

    get_response = client.get(
        f"/roadmaps/{roadmap_id}"
    )

    assert get_response.status_code == 404


def test_invalid_status(client):
    roadmap = {
        "title": "Learn FastAPI",
        "description": "Testing validation",
        "status": "invalid_status",
        "priority": "high"
    }

    response = client.post(
        "/roadmaps",
        json=roadmap
    )

    assert response.status_code == 422


def test_short_title(client):
    roadmap = {
        "title": "Hi",
        "description": "Testing title validation",
        "status": "in_progress",
        "priority": "high"
    }

    response = client.post(
        "/roadmaps",
        json=roadmap
    )

    assert response.status_code == 422