def test_register_and_login(client):
    r = client.post("/api/auth/register", json={"email": "x@x.com", "password": "123456"})
    assert r.status_code == 201

    l = client.post("/api/auth/login", json={"email": "x@x.com", "password": "123456"})
    assert l.status_code == 200
    assert "access_token" in l.get_json()
