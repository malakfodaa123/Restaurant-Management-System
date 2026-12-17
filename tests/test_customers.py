
import pytest
from customers import Customers


def test_add_customer():
    customers = Customers()

    result = customers.add_customer(
        1, "Ahmed", "01012345678"
    )

    assert result == True
    assert customers.count_customers() == 1


def test_search_customer():
    customers = Customers()
    customers.add_customer(1, "Ahmed", "01012345678")

    result = customers.search_customer(1)

    assert result["name"] == "Ahmed"


def test_remove_customer():
    customers = Customers()
    customers.add_customer(1, "Ahmed", "01012345678")

    result = customers.remove_customer(1)

    assert result == True
    assert customers.count_customers() == 0


def test_count_customers():
    customers = Customers()
    customers.add_customer(1, "Ahmed", "01012345678")
    customers.add_customer(2, "Mona", "01112345678")

    assert customers.count_customers() == 2


def test_add_customer_with_empty_name():
    customers = Customers()

    with pytest.raises(ValueError):
        customers.add_customer(1, "", "01012345678")


def test_add_customer_with_empty_phone():
    customers = Customers()

    with pytest.raises(ValueError):
        customers.add_customer(1, "Ahmed", "")


def test_search_nonexistent_customer():
    customers = Customers()

    assert customers.search_customer(99) is None


def test_remove_nonexistent_customer():
    customers = Customers()

    assert customers.remove_customer(99) == False
    
@pytest.mark.parametrize("phone", [
    "abc",
    "010123",
    "010123456789",
    "02012345678",
    "01012abc678"
])
def test_add_customer_with_invalid_phone(phone):
    customers = Customers()

    with pytest.raises(ValueError):
        customers.add_customer(1, "Ahmed", phone)