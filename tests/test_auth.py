def test_register(client):

    response = client.post(
        "/auth/register",
        json={
            "name": "Ali",
            "email": "ali@test.com",
            "password": "123456",
            "role": "user"
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["name"] == "Ali"
    assert data["email"] == "ali@test.com"
    assert data["role"] == "user"


def test_login(client):

    client.post(
        "/auth/register",
        json={
            "name": "Ali",
            "email": "ali@test.com",
            "password": "123456",
            "role": "user"
        }
    )

    response = client.post(
        "/auth/login",
        data={
            "username": "ali@test.com",
            "password": "123456"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert "access_token" in data
    assert data["token_type"] == "bearer"