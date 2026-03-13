from store.supermarket import Supermarket

from store.dataloader import load_fruits, load_vegetables

def main():

    bangalore_store = Supermarket("Bangalore", "8 AM - 10 PM", "+91 9876543210")

    fruits = load_fruits()
    vegetables = load_vegetables()

    bangalore_store.add_item(fruits)
    bangalore_store.add_item(vegetables)
    bangalore_store.display_inventory()
    bangalore_store.remove_item("Banana")
    item = bangalore_store.search_item("Carrot")
    if item:
        item.add_stock(5)
        item.reduce_stock(2)
    
if __name__ == "__main__":
    main()
