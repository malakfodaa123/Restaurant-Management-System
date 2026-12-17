
class Customers:
    def __init__(self):
        self.customers = []

    def add_customer(self, customer_id, name, phone):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Customer name cannot be empty")

        if not isinstance(phone, str) or not phone.strip():
            raise ValueError("Customer phone cannot be empty")

        phone = phone.strip()

        if (len(phone) != 11
                or not phone.isdigit()
                or not phone.startswith(("010", "011", "012", "015"))):
            raise ValueError("Invalid Egyptian phone number")

        if self.search_customer(customer_id):
            return False

        customer = {
            "id": customer_id,
            "name": name.strip(),
            "phone": phone
        }

        self.customers.append(customer)
        return True

    def search_customer(self, customer_id):
        for customer in self.customers:
            if customer["id"] == customer_id:
                return customer

        return None

    def remove_customer(self, customer_id):
        customer = self.search_customer(customer_id)

        if customer:
            self.customers.remove(customer)
            return True

        return False

    def count_customers(self):
        return len(self.customers)

    def display_customers(self):
        return self.customers
