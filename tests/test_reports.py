
import pytest
from menu import Menu
from customers import Customers
from orders import Orders
from reports import Reports


@pytest.fixture
def reports():
    menu = Menu()
    menu.add_item(1, "Burger", 150)
    menu.add_item(2, "Pizza", 200)

    customers = Customers()
    customers.add_customer(1, "Ahmed", "01012345678")

    orders = Orders(customers, menu)

    orders.create_order(1, 1)
    orders.add_item_to_order(1, 1, 2)

    orders.create_order(2, 1)
    orders.add_item_to_order(2, 2, 1)

    return Reports(orders)


def test_total_sales(reports):
    assert reports.total_sales() == 500


def test_orders_count(reports):
    assert reports.orders_count() == 2


def test_sales_summary(reports):
    result = reports.sales_summary()

    assert result["total_sales"] == 500
    assert result["orders_count"] == 2


def test_empty_sales_report():
    menu = Menu()
    customers = Customers()
    orders = Orders(customers, menu)

    reports = Reports(orders)

    assert reports.total_sales() == 0
    assert reports.orders_count() == 0


def test_sales_after_removing_order(reports):
    reports.orders.remove_order(1)

    assert reports.total_sales() == 200
    assert reports.orders_count() == 1
