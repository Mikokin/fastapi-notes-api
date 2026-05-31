import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from main import app
from fastapi.testclient import TestClient

client = TestClient(app)

def test_create_note():

    response = client.post(
        "/notes/",
        json={
            "title": "pytest note",
            "content": "pytest content"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["title"] == "pytest note"
    assert data["content"] == "pytest content"

def test_get_note():

    create_response = client.post(
        "/notes/",
        json={
            "title": "get test",
            "content": "content"
        }
    )

    note_id = create_response.json()["id"]

    response = client.get(
        f"/notes/{note_id}"
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == note_id

def test_get_nonexistent_note():

    response = client.get(
        "/notes/999999"
    )

    assert response.status_code == 404

def test_update_note():
    note = {
        "title": "Old title",
        "content": "Old content"
    }

    create_response = client.post("/notes/", json=note)
    note_id = create_response.json()["id"]

    updated_note = {
        "title": "New title",
        "content": "New content"
    }

    response = client.put(f"/notes/{note_id}", json=updated_note)

    assert response.status_code == 200
    assert response.json()["title"] == "New title"
    assert response.json()["content"] == "New content"

def test_delete_note():
    note = {
        "title": "Delete me",
        "content": "Delete content"
    }

    create_response = client.post("/notes/", json=note)
    note_id = create_response.json()["id"]

    delete_response = client.delete(f"/notes/{note_id}")

    assert delete_response.status_code == 200

    get_response = client.get(f"/notes/{note_id}")

    assert get_response.status_code == 404