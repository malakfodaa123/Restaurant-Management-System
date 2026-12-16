
from menu import Menu
from customers import Customers
from orders import Orders
from inventory import Inventory
from billing import Billing
from reports import Reports


# Initialize System
restaurant_menu = Menu()
customers = Customers()
inventory = Inventory()

orders = Orders(customers, restaurant_menu)
billing = Billing(orders)
reports = Reports(orders)


# Add Menu Items
restaurant_menu.add_item(1, "Classic Burger", 150)
restaurant_menu.add_item(2, "Chicken Sandwich", 120)
restaurant_menu.add_item(3, "French Fries", 50)


# Add Customer
customers.add_customer(1, "Ahmed", "01012345678")


# Add Inventory
inventory.add_stock(1, "Beef", 20)
inventory.add_stock(2, "Chicken", 15)
inventory.add_stock(3, "Potatoes", 30)


# Display Menu
print("\n===== Restaurant Menu =====")

for item in restaurant_menu.display_menu():
    print(item)


# Create Order
print("\n===== Order Management =====")

orders.create_order(1, 1)
orders.add_item_to_order(1, 1, 2)
orders.add_item_to_order(1, 3, 1)

print("Order Created Successfully!")


# Reduce Inventory
print("\n===== Updating Inventory =====")

inventory.reduce_stock(1, 2)
inventory.reduce_stock(3, 1)

print("Inventory Updated Successfully!")

for item in inventory.display_inventory():
    print(item)



print("\n===== Customer Bill =====")

bill = billing.generate_bill(1, 10)
print(bill)

print("\n===== Sales Report =====")

print("Total Sales:", reports.total_sales())
print("Orders Count:", reports.orders_count())
print("Sales Summary:", reports.sales_summary())
