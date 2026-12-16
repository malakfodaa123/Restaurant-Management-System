
class Reports:
    def __init__(self, orders):
        self.orders = orders

    def total_sales(self):
        total = 0

        for order in self.orders.display_orders():
            order_total = self.orders.calculate_order_total(order["id"])

            if order_total is not None:
                total += order_total

        return total

    def orders_count(self):
        return self.orders.count_orders()

    def sales_summary(self):
        return {
            "total_sales": self.total_sales(),
            "orders_count": self.orders_count()
        }

