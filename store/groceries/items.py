class Item:

    def __init__(self, name, price, quantity):
        self._name = name
        self._price = price
        self._quantity = quantity

    def display_item_info(self):
        return f"Item : {self._name}, price: {self._price} INR, Quantity: {self._quantity} kg"
    

    def add_stock(self, additional_quantity):
            self._quantity += additional_quantity
            print(f"Updated stock for {self._name}: {self._quantity}")
    
    def reduce_stock(self, sold_quantity):
        if sold_quantity > self._quantity:
            raise ValueError("Not enough stock available")
        else:
            self._quantity -= sold_quantity
            print(f"Updated stock for {self._name}: {self._quantity}")

        