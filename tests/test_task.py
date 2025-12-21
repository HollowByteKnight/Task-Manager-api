def test_create_and_list_tasks(client, auth_header):
    c = client.post("/api/tasks", headers=auth_header, json={"title": "t1"})
    assert c.status_code == 201

    g = client.get("/api/tasks", headers=auth_header)
    assert g.status_code == 200
    assert len(g.get_json()) == 1
