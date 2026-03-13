from store.groceries.items import Item

class Fruit(Item):
    
    def __init__(self, name, price, quantity, is_seedless):
        super().__init__(name, price, quantity)
        self.is_seedless = is_seedless

    def display_item_info(self):
        return super().display_item_info(), f"Seedless: {'Yes' if self.is_seedless else 'No'}"
    
    