import pytest
from models.schemas import ItemResponse
from utils.data_generator import random_item_title

@pytest.mark.api
def test_create_and_delete_item(items_client):
    title = random_item_title()
    create_res = items_client.create_item(title=title)
    assert create_res.status_code == 200

    item = ItemResponse(**create_res.json())
    assert item.title == title

    del_res = items_client.delete_item(item.id)
    assert del_res.status_code == 200

@pytest.mark.api
@pytest.mark.security
def test_get_items_unauthorized(unauth_items_client):
    res = unauth_items_client.get_items()
    assert res.status_code == 401
