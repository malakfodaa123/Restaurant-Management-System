
class Inventory:
    def __init__(self):
        self.items = []

    def add_stock(self, item_id, name, quantity):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Item name cannot be empty")

        if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity <= 0:
            raise ValueError("Quantity must be a positive integer")

        item = self.search_item(item_id)

        if item:
            item["quantity"] += quantity
            return True

        self.items.append({
            "id": item_id,
            "name": name.strip(),
            "quantity": quantity
        })

        return True

    def search_item(self, item_id):
        for item in self.items:
            if item["id"] == item_id:
                return item
        return None

    def reduce_stock(self, item_id, quantity):
        if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity <= 0:
            raise ValueError("Quantity must be a positive integer")

        item = self.search_item(item_id)

        if not item:
            return False

        if item["quantity"] < quantity:
            return False

        item["quantity"] -= quantity
        return True

    def check_stock(self, item_id):
        item = self.search_item(item_id)

        if item:
            return item["quantity"]

        return None

    def count_items(self):
        return len(self.items)

    def display_inventory(self):
        return self.items
