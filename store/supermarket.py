class Supermarket:

    country = "India"
    __store_name = "Mega Mart"
    mode = "Online and Offline"
    __payment_methods = ["Cash", "Credit Card", "Debit Card", "UPI", "Net Banking"]
 
    def __init__(self, location, operating_hours, contact_number):
        self.location = location
        self._operating_hours = operating_hours
        self.__contact_number = contact_number
        self.inventory = []
        
    @classmethod
    def show_store_name(cls):
        return f"Store name : {cls.__store_name}"
    
    @classmethod
    def payment_options(cls):
        return f"Payment Options: {', '.join(cls.__payment_methods)}"
    
    @property
    def operating_hours(self):
        return self._operating_hours

    @operating_hours.setter
    def operating_hours(self, new_timings):
        self._operating_hours = new_timings

    @property
    def contact_number(self):
        return self.__contact_number
    
    @contact_number.setter
    def contact_number(self, new_number):
        self.__contact_number = new_number

    def add_item(self, items):
        for item in items:
            self.inventory.append(item)

    def display_inventory(self):
        print("\nInventory details:\n")
        for item in self.inventory:
            print(item.display_item_info())

    def remove_item(self, name):
        for item in self.inventory:
            if item._name.lower() == name.lower():
                self.inventory.remove(item)
                print(f"{name} removed from inventory")
                break
        else:
            print(f"{name} not found in inventory")

    def search_item(self, name):
        for item in self.inventory:
            if item._name.lower() == name.lower():
                return item
        return None

    @staticmethod
    def offer_deals():
        return f"Shop for more than 5000 INR and get 10% off on next purchase"
    
    @staticmethod
    def customer_loyalty_segment(customer_points):
        if customer_points >= 10000:
            return "Platinum"
        elif 6000 <=customer_points < 10000:
            return "Gold"
        elif 3000 <=customer_points < 6000:
            return "Silver"
        else:
            return "Bronze"
