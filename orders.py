
class Orders:
    def __init__(self, customers, menu):
        self.customers = customers
        self.menu = menu
        self.orders = []

    def create_order(self, order_id, customer_id):
        if not self.customers.search_customer(customer_id):
            return False

        if self.search_order(order_id):
            return False

        order = {
            "id": order_id,
            "customer_id": customer_id,
            "items": []
        }

        self.orders.append(order)
        return True

    def search_order(self, order_id):
        for order in self.orders:
            if order["id"] == order_id:
                return order
        return None

    def add_item_to_order(self, order_id, item_id, quantity):
        order = self.search_order(order_id)
        if not order:
            return False

        if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity <= 0:
            raise ValueError("Quantity must be a positive integer")

        menu_item = self.menu.search_item(item_id)
        if not menu_item:
            return False

        for item in order["items"]:
            if item["item_id"] == item_id:
                item["quantity"] += quantity
                return True

        order["items"].append({
            "item_id": item_id,
            "name": menu_item["name"],
            "price": menu_item["price"],
            "quantity": quantity
        })

        return True

    def calculate_order_total(self, order_id):
        order = self.search_order(order_id)
        if not order:
            return None

        total = 0
        for item in order["items"]:
            total += item["price"] * item["quantity"]

        return total

    def remove_order(self, order_id):
        order = self.search_order(order_id)
        if order:
            self.orders.remove(order)
            return True
        return False

    def count_orders(self):
        return len(self.orders)

    def display_orders(self):
        return self.orders
