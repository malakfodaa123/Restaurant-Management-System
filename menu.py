
class Menu:
    def __init__(self):
        self.items = []

    def add_item(self, item_id, name, price):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Item name cannot be empty")

        if not isinstance(price, (int, float)) or isinstance(price, bool) or price <= 0:
            raise ValueError("Price must be a positive number")

        if self.search_item(item_id):
            return False

        item = {
            "id": item_id,
            "name": name.strip(),
            "price": price
        }

        self.items.append(item)
        return True

    def search_item(self, item_id):
        for item in self.items:
            if item["id"] == item_id:
                return item

        return None

    def display_menu(self):
        return self.items

    def count_items(self):
        return len(self.items)

    def remove_item(self, item_id):
        item = self.search_item(item_id)

        if item:
            self.items.remove(item)
            return True

        return False
