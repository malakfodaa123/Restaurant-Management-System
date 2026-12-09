
from menu import Menu

restaurant_menu = Menu()

restaurant_menu.add_item(1, "Classic Burger", 150)
restaurant_menu.add_item(2, "Chicken Sandwich", 120)
restaurant_menu.add_item(3, "French Fries", 50)

print("===== Restaurant Menu =====")

for item in restaurant_menu.display_menu():
    print(item)

print("Total Menu Items:", restaurant_menu.count_items())
