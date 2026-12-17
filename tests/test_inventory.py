
import pytest
from inventory import Inventory


@pytest.fixture
def inventory():
    inv = Inventory()
    inv.add_stock(1, "Beef", 20)
    inv.add_stock(2, "Cheese", 10)
    return inv


def test_add_stock(inventory):
    assert inventory.add_stock(3, "Chicken", 15) == True
    assert inventory.check_stock(3) == 15


def test_add_more_stock(inventory):
    inventory.add_stock(1, "Beef", 10)
    assert inventory.check_stock(1) == 30


def test_search_item(inventory):
    result = inventory.search_item(1)
    assert result["name"] == "Beef"


def test_reduce_stock(inventory):
    assert inventory.reduce_stock(1, 5) == True
    assert inventory.check_stock(1) == 15


def test_reduce_more_than_available(inventory):
    assert inventory.reduce_stock(1, 50) == False
    assert inventory.check_stock(1) == 20


def test_reduce_nonexistent_item(inventory):
    assert inventory.reduce_stock(99, 5) == False


def test_check_nonexistent_item(inventory):
    assert inventory.check_stock(99) is None


def test_invalid_quantity(inventory):
    with pytest.raises(ValueError):
        inventory.add_stock(3, "Chicken", 0)


def test_count_items(inventory):
    assert inventory.count_items() == 2


def test_display_inventory(inventory):
    assert len(inventory.display_inventory()) == 2
def test_check_low_stock(inventory):
    result = inventory.check_low_stock(10)

    assert len(result) == 1
    assert result[0]["name"] == "Cheese"


def test_check_low_stock_no_items(inventory):
    result = inventory.check_low_stock(5)

    assert result == []


def test_check_low_stock_includes_threshold(inventory):
    result = inventory.check_low_stock(20)

    assert len(result) == 2