def test_create_post(client):

    client.post(
        "/auth/register",
        json={
            "name": "Ali",
            "email": "ali@test.com",
            "password": "123456",
            "role": "user"
        }
    )


    login = client.post(
        "/auth/login",
        data={
            "username": "ali@test.com",
            "password": "123456"
        }
    )


    token = login.json()["access_token"]


    headers = {
        "Authorization": f"Bearer {token}"
    }


    response = client.post(
        "/posts/",
        json={
            "title": "My First Post",
            "content": "Hello World"
        },
        headers=headers
    )


    assert response.status_code == 201


    data = response.json()


    assert data["title"] == "My First Post"
    assert data["content"] == "Hello World"
    assert data["user"]["id"] == 1
    assert data["user"]["name"] == "Ali"

def test_cannot_edit_someone_else_post(client):

    client.post(
        "/auth/register",
        json={
            "name": "User A",
            "email": "usera@test.com",
            "password": "123456",
            "role": "user"
        }
    )


    login_a = client.post(
        "/auth/login",
        data={
            "username": "usera@test.com",
            "password": "123456"
        }
    )


    token_a = login_a.json()["access_token"]


    headers_a = {
        "Authorization": f"Bearer {token_a}"
    }


    post = client.post(
        "/posts/",
        json={
            "title": "Secret",
            "content": "Only Mine"
        },
        headers=headers_a
    )


    post_id = post.json()["id"]


    client.post(
        "/auth/register",
        json={
            "name": "User B",
            "email": "userb@test.com",
            "password": "123456",
            "role": "user"
        }
    )


    login_b = client.post(
        "/auth/login",
        data={
            "username": "userb@test.com",
            "password": "123456"
        }
    )


    token_b = login_b.json()["access_token"]


    headers_b = {
        "Authorization": f"Bearer {token_b}"
    }


    response = client.put(
        f"/posts/{post_id}",
        json={
            "title": "Hack",
            "content": "Hack"
        },
        headers=headers_b
    )


    assert response.status_code == 403