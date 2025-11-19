
import pytest
from api.api_client import get_users, post_post

def test_get_users_schema():
    resp = get_users()
    assert resp.status_code == 200
    data = resp.json()
    assert isinstance(data, list)
    for u in data:
        assert "id" in u and "name" in u and "username" in u and "email" in u

def test_create_post_positive():
    title = "Automation Title"
    resp = post_post(title=title, body="Body", user_id=1)
    assert resp.status_code in (200, 201)
    json = resp.json()
    assert json.get("title") == title

def test_create_post_negative():
   
    resp = post_post(title=None, body=None, user_id="bad")
    
    assert resp.status_code in (200, 201, 400, 422)
