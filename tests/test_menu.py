
import pytest
from menu import Menu


@pytest.fixture
def menu():
    restaurant_menu = Menu()
    restaurant_menu.add_item(1, "Burger", 150)
    restaurant_menu.add_item(2, "Pizza", 200)

    return restaurant_menu


def test_add_item():
    restaurant_menu = Menu()

    result = restaurant_menu.add_item(3, "Fries", 50)

    assert result == True
    assert restaurant_menu.count_items() == 1


def test_search_item(menu):
    result = menu.search_item(1)

    assert result["name"] == "Burger"


def test_remove_item(menu):
    result = menu.remove_item(1)

    assert result == True
    assert menu.count_items() == 1


def test_update_item(menu):
    result = menu.update_item(1, "Cheese Burger", 180)

    assert result == True
    assert menu.search_item(1)["name"] == "Cheese Burger"
    assert menu.search_item(1)["price"] == 180


def test_count_items(menu):
    assert menu.count_items() == 2


def test_add_item_with_empty_name():
    restaurant_menu = Menu()

    with pytest.raises(ValueError):
        restaurant_menu.add_item(3, "", 150)


@pytest.mark.parametrize("price", [0, -50, -100])
def test_add_item_with_invalid_price(price):
    restaurant_menu = Menu()

    with pytest.raises(ValueError):
        restaurant_menu.add_item(3, "Burger", price)


def test_fixture_independence(menu):
    menu.remove_item(1)

    assert menu.count_items() == 1


@pytest.mark.parametrize("price", [float("nan"), float("inf"), float("-inf")])
def test_add_item_with_non_finite_price(price):
    restaurant_menu = Menu()

    with pytest.raises(ValueError):
        restaurant_menu.add_item(3, "Burger", price)


@pytest.mark.parametrize("price", [float("nan"), float("inf"), float("-inf")])
def test_update_item_with_non_finite_price(menu, price):
    with pytest.raises(ValueError):
        menu.update_item(1, "Cheese Burger", price)

