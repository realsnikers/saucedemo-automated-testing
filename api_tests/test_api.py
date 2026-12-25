import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def test_get_single_post():
    response = requests.get(f"{BASE_URL}/posts/1")

    assert response.status_code == 200

    data = response.json()
    assert isinstance(data, dict)
    assert "userId" in data
    assert "id" in data
    assert "title" in data
    assert "body" in data


def test_get_all_posts():
    response = requests.get(f"{BASE_URL}/posts")

    assert response.status_code == 200

    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0

    assert isinstance(data[0], dict)
    assert "id" in data[0]
    assert "title" in data[0]


def test_get_user():
    response = requests.get(f"{BASE_URL}/users/1")

    assert response.status_code == 200

    data = response.json()
    assert isinstance(data, dict)
    assert "id" in data
    assert "name" in data
    assert "email" in data


def test_get_post_comments():
    response = requests.get(f"{BASE_URL}/posts/1/comments")

    assert response.status_code == 200

    data = response.json()
    assert isinstance(data, list)

    if data:
        assert "postId" in data[0]
        assert "email" in data[0]
        assert "body" in data[0]


def test_create_post():
    payload = {
        "title": "QA API Test",
        "body": "Testing post creation",
        "userId": 1
    }

    response = requests.post(
        f"{BASE_URL}/posts",
        json=payload
    )

    assert response.status_code == 201

    data = response.json()
    assert isinstance(data, dict)
    assert "id" in data
    assert data["title"] == payload["title"]
    assert data["body"] == payload["body"]


def test_get_nonexistent_post():
    response = requests.get(f"{BASE_URL}/posts/999999")

    assert response.status_code == 404


def test_response_time():
    response = requests.get(f"{BASE_URL}/posts/1")

    assert response.status_code == 200
    assert response.elapsed.total_seconds() < 2
