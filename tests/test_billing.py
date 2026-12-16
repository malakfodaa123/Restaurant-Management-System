
import pytest
from menu import Menu
from customers import Customers
from orders import Orders
from billing import Billing


@pytest.fixture
def billing():
    menu = Menu()
    menu.add_item(1, "Burger", 150)

    customers = Customers()
    customers.add_customer(1, "Ahmed", "01012345678")

    orders = Orders(customers, menu)
    orders.create_order(1, 1)
    orders.add_item_to_order(1, 1, 2)

    return Billing(orders)


def test_calculate_subtotal(billing):
    assert billing.calculate_subtotal(1) == 300


def test_apply_discount(billing):
    assert billing.apply_discount(300, 10) == 270


def test_generate_bill(billing):
    result = billing.generate_bill(1, 10)

    assert result["subtotal"] == 300
    assert result["discount_percentage"] == 10
    assert result["total"] == 270


def test_generate_bill_without_discount(billing):
    result = billing.generate_bill(1)

    assert result["total"] == 300


def test_generate_bill_for_nonexistent_order(billing):
    assert billing.generate_bill(99) is None


@pytest.mark.parametrize("discount", [-10, 101])
def test_invalid_discount(billing, discount):
    with pytest.raises(ValueError):
        billing.apply_discount(300, discount)


def test_full_discount(billing):
    assert billing.apply_discount(300, 100) == 0


def test_zero_discount(billing):
    assert billing.apply_discount(300, 0) == 300



def test_apply_discount_regression():
    billing = Billing(None)

    result = billing.apply_discount(200, 10)

    assert result == 180
