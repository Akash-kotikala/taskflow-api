
def register_user(client, username, email):
    return client.post(
        "/auth/register",
        json={
            "username": username,
            "email": email,
            "password": "StrongPassword123"
        }
    )


def login_user(client, email):
    response = client.post(
        "/auth/login",
        json={
            "email": email,
            "password": "StrongPassword123"
        }
    )

    return response.json()["access_token"]


def test_register_user(client):
    response = register_user(
        client, "akash", "akash@example.com"
    )

    assert response.status_code == 201
    assert response.json()["username"] == "akash"


def test_login_user(client):
    register_user(client, "akash", "akash@example.com")

    response = client.post(
        "/auth/login",
        json={
            "email": "akash@example.com",
            "password": "StrongPassword123"
        }
    )

    assert response.status_code == 200
    assert "access_token" in response.json()


def test_invalid_login(client):
    register_user(client, "akash", "akash@example.com")

    response = client.post(
        "/auth/login",
        json={
            "email": "akash@example.com",
            "password": "wrongpassword"
        }
    )

    assert response.status_code == 401


def test_protected_route_without_token(client):
    response = client.get("/users/me")

    assert response.status_code == 401


def test_create_and_get_task(client):
    register_user(client, "akash", "akash@example.com")

    token = login_user(client, "akash@example.com")

    headers = {"Authorization": f"Bearer {token}"}

    create_response = client.post(
        "/tasks/",
        json={
            "title": "Learn FastAPI",
            "description": "Build TaskFlow API"
        },
        headers=headers
    )

    assert create_response.status_code == 201

    task_id = create_response.json()["id"]

    get_response = client.get(
        f"/tasks/{task_id}",
        headers=headers
    )

    assert get_response.status_code == 200
    assert get_response.json()["title"] == "Learn FastAPI"


def test_user_cannot_access_another_users_task(client):
    # First user creates a task
    register_user(client, "user1", "user1@example.com")
    token1 = login_user(client, "user1@example.com")

    response = client.post(
        "/tasks/",
        json={"title": "Private task"},
        headers={"Authorization": f"Bearer {token1}"}
    )

    task_id = response.json()["id"]

    # Second user tries to access it
    register_user(client, "user2", "user2@example.com")
    token2 = login_user(client, "user2@example.com")

    response = client.get(
        f"/tasks/{task_id}",
        headers={"Authorization": f"Bearer {token2}"}
    )

    assert response.status_code == 404
