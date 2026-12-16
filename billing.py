
class Billing:
    def __init__(self, orders):
        self.orders = orders

    def calculate_subtotal(self, order_id):
        return self.orders.calculate_order_total(order_id)

    def apply_discount(self, subtotal, discount_percentage):
        if not isinstance(discount_percentage, (int, float)) or isinstance(discount_percentage, bool) or not 0 <= discount_percentage <= 100:
            raise ValueError("Discount must be between 0 and 100")

        return subtotal - (subtotal * discount_percentage / 100)

    def generate_bill(self, order_id, discount_percentage=0):
        subtotal = self.calculate_subtotal(order_id)

        if subtotal is None:
            return None

        total = self.apply_discount(subtotal, discount_percentage)

        return {
            "order_id": order_id,
            "subtotal": subtotal,
            "discount_percentage": discount_percentage,
            "total": round(total, 2)
        }
   