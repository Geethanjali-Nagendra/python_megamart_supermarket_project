import json
from pathlib import Path
from store.groceries.fruits import Fruit
from store.groceries.vegetables import Vegetable

DATA_PATH = Path(__file__).resolve().parent.parent / "data"

def load_fruits():
    with open(DATA_PATH / "fruits.json", "r") as file:
        data = json.load(file)

    fruits = []

    for item in data["fruits"]:
        fruit = Fruit(
            name=item["name"],
            price=item["price_per_kg"],
            quantity=item["weight_kg"],
            is_seedless=item["is_seedless"]
        )
        fruits.append(fruit)

    return fruits


def load_vegetables():
    with open(DATA_PATH / "vegetables.json", "r") as file:
        data = json.load(file)

    vegetables = []

    for item in data["vegetables"]:
        vegetable = Vegetable(
            name=item["name"],
            price=item["price_per_kg"],
            quantity=item["weight_kg"],
            is_organic=item["is_organic"]
        )
        vegetables.append(vegetable)

    return vegetables
   
# fruit = load_fruits()
# print(fruit[0]._name, fruit[0]._price, fruit[0]._quantity, fruit[0].is_seedless)
