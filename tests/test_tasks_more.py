import pytest


def auth_header(token: str) -> dict:
    return {"Authorization": f"Bearer {token}"}


def test_tasks_requires_auth(client):
    r = client.get("/api/tasks")
    assert r.status_code in (401, 422)

    r = client.post("/api/tasks", json={"title": "x"})
    assert r.status_code in (401, 422)


def test_update_and_delete_task_flow(client, user_token):
    token = user_token
    # create
    r = client.post(
        "/api/tasks",
        headers=auth_header(token),
        json={"title": "t1", "description": "d1"},
    )
    assert r.status_code == 201
    task_id = r.get_json()["id"]

    # update
    r = client.put(
        f"/api/tasks/{task_id}",
        headers=auth_header(token),
        json={"title": "t2", "description": "d2", "is_completed": True},
    )
    assert r.status_code == 200
    data = r.get_json()
    assert data["title"] == "t2"
    assert data["is_completed"] is True

    # delete
    r = client.delete(f"/api/tasks/{task_id}", headers=auth_header(token))
    assert r.status_code in (200, 204)

    # get after delete
    r = client.get(f"/api/tasks/{task_id}", headers=auth_header(token))
    assert r.status_code in (404, 410)


def test_cross_user_access_denied(client, user_token, other_user_token):
    # user A creates task
    r = client.post(
        "/api/tasks",
        headers=auth_header(user_token),
        json={"title": "secret"},
    )
    assert r.status_code == 201
    task_id = r.get_json()["id"]

    # user B tries to access/update/delete
    r = client.get(f"/api/tasks/{task_id}", headers=auth_header(other_user_token))
    assert r.status_code in (403, 404)

    r = client.put(
        f"/api/tasks/{task_id}",
        headers=auth_header(other_user_token),
        json={"title": "hack"},
    )
    assert r.status_code in (403, 404)

    r = client.delete(f"/api/tasks/{task_id}", headers=auth_header(other_user_token))
    assert r.status_code in (403, 404)
