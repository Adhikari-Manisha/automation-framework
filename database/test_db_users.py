# database/test_db_users.py
from database.db_client import init_schema, insert_user, get_active_count, get_user_names_sorted, get_ids
from api.api_client import get_users

def test_db_basic_operations(tmp_path):
    init_schema()
    insert_user(1, "Manisha", "active")
    insert_user(2, "Anisha", "inactive")
    insert_user(3, "Sita", "active")

    assert get_active_count() == 2
    assert get_user_names_sorted() == ["Manisha", "Anisha", "Sita"]

def test_db_api_integration_id_uniqueness():
    init_schema()
    users = get_users().json()
    # store into DB
    for u in users:
        insert_user(u["id"], u["name"], "active")
    ids = get_ids()
    assert len(ids) == len(set(ids))
