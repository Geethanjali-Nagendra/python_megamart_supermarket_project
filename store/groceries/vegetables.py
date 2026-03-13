from store.groceries.items import Item

class Vegetable(Item):

    def __init__(self, name, price, quantity, is_organic):
        super().__init__(name, price, quantity)
        self.is_organic = is_organic

    def display_item_info(self):
        return super().display_item_info(), f"Organic: {'Yes' if self.is_organic else 'No'}"
    


