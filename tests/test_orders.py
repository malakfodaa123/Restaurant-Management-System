
import pytest
from menu import Menu
from customers import Customers
from orders import Orders


@pytest.fixture
def setup_orders():
    menu = Menu()
    menu.add_item(1, "Burger", 150)
    menu.add_item(2, "Pizza", 200)

    customers = Customers()
    customers.add_customer(1, "Ahmed", "01012345678")

    orders = Orders(customers, menu)
    orders.create_order(1, 1)

    return orders


def test_create_order(setup_orders):
    assert setup_orders.count_orders() == 1


def test_create_order_with_nonexistent_customer():
    menu = Menu()
    customers = Customers()
    orders = Orders(customers, menu)

    assert orders.create_order(1, 99) == False


def test_add_item_to_order(setup_orders):
    result = setup_orders.add_item_to_order(1, 1, 2)

    assert result == True
    assert setup_orders.calculate_order_total(1) == 300


def test_add_nonexistent_menu_item(setup_orders):
    assert setup_orders.add_item_to_order(1, 99, 1) == False


def test_add_item_with_invalid_quantity(setup_orders):
    with pytest.raises(ValueError):
        setup_orders.add_item_to_order(1, 1, 0)


def test_calculate_order_total(setup_orders):
    setup_orders.add_item_to_order(1, 1, 2)
    setup_orders.add_item_to_order(1, 2, 1)

    assert setup_orders.calculate_order_total(1) == 500


def test_search_order(setup_orders):
    result = setup_orders.search_order(1)

    assert result["customer_id"] == 1


def test_remove_order(setup_orders):
    assert setup_orders.remove_order(1) == True
    assert setup_orders.count_orders() == 0


def test_remove_nonexistent_order(setup_orders):
    assert setup_orders.remove_order(99) == False

@pytest.mark.parametrize("quantity", [-1, -5, 2.5, "two", True])
def test_add_item_with_invalid_quantity_values(setup_orders, quantity):
    with pytest.raises(ValueError):
        setup_orders.add_item_to_order(1, 1, quantity)
