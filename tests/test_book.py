

def test_create_book(client):

    author_response = client.post(
        "/authors",
        json={
            "name": "Book Author",
            "bio": "Author Bio"
        }
    )

    author_id = author_response.json()["id"]

  
    response = client.post(
        "/books",
        json={
            "title": "Test Book",
            "isbn": "ISBN-1001",
            "published_date": "2024-01-01",
            "author_id": author_id
        }
    )

    assert response.status_code == 200

    data = response.json()
    assert data["title"] == "Test Book"
    assert data["author"]["id"] == author_id
