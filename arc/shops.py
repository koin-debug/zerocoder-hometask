class Store:

    def __init__(self, name, address):
        self.name = name
        self.address = address
        self.items = {}

    def add_item(self, item_name, price):
        self.items[item_name] = price

    def remove_item(self, item_name):
        if item_name in self.items:
            del self.items[item_name]

    def get_item_price(self, item_name):
        return self.items.get(item_name)

    def update_price(self, item_name, new_price):
        if item_name in self.items:
            self.items[item_name] = new_price
        else:
            return "Товар не найден"

store1 = Store("Пятерочка", "Ленина 10")
store2 = Store("Дикси", "Тверская 5")
store3 = Store("Лента", "Ставропольская 15")

store1.add_item("Молоко", 100)
store1.add_item("Хлеб", 50)
store1.add_item("Яйца", 200)
store2.add_item("Молоко", 90)
store2.add_item("Хлеб", 45)
store3.add_item("Молоко", 110)
store3.add_item("Хлеб", 55)
store3.add_item("Яйца", 210)

store1.update_price("Молоко", 95)

store2.remove_item("Хлеб")

store1_price = store1.get_item_price("Молоко")
print(f"Цена на молоко в магазине {store1.name}: {store1_price}")

store2_price = store2.get_item_price("Молоко")
print(f"Цена на молоко в магазине {store2.name}: {store2_price}")

store3_price = store3.get_item_price("Молоко")
print(f"Цена на молоко в магазине {store3.name}: {store3_price}")

store1_price = store1.get_item_price("Сыр")
print(f"Цена на сыр в магазине {store1.name}: {store1_price}")

print(store1.update_price("Сыр", 300))  # Товар не найден