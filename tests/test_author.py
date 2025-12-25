

def test_create_author(client):
    response = client.post(
        "/authors",
        json={
            "name": "Test Author",
            "bio": "Test Author Bio"
        }
    )

    assert response.status_code == 200

    data = response.json()
    assert data["name"] == "Test Author"
    assert "id" in data

