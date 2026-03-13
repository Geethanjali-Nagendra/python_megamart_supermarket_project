# python_megamart_supermarket_project

Mega Mart Supermarket Inventory System - Personal learning project for practicing Python software design and OOP concepts.

## Overview

Mega Mart is a simple Python-based supermarket inventory management system.
The project demonstrates core Object-Oriented Programming (OOP) concepts such as:

* Inheritance
* Composition
* Encapsulation
* Modular project structure
* JSON-based data loading

The system simulates a supermarket chain called "Mega Mart" operating in multiple locations across India. Each store maintains its own inventory consisting of fruits and vegetables.

## Project Structure

python_megamart_supermarket_project/
│
├── store/
│   ├── __init__.py
│   ├── supermarket.py
│   ├── dataloader.py
│   │
│   └── groceries/
│       ├── __init__.py
│       ├── items.py
│       ├── fruits.py
│       └── vegetables.py
│
├── data/
│   ├── fruits.json
│   └── vegetables.json
│
└── main.py

## Features

### Supermarket Management

* Create supermarket branches at different locations
* Maintain inventory for each store
* Add items to store inventory
* Remove items from inventory
* Search items in inventory
* Display available inventory

### Item Management

Each item includes:

* Name
* Price
* Quantity

Supported operations:

* Display item details
* Add stock
* Reduce stock

### Data Loading

* Fruits and vegetables data are stored in JSON files
* DataLoader reads JSON and converts them into Python objects

## Object-Oriented Design

### Inheritance

Item
 ├── Fruit
 └── Vegetable

### Composition

Supermarket
     │
     └── Inventory (list of Item objects)

The supermarket **has items**, but **is not an item**, so composition is used instead of inheritance.

## Example Workflow

1. Load fruits and vegetables from JSON files
2. Create a supermarket object
3. Add items to the store inventory
4. Perform operations such as:

   * Display inventory
   * Search items
   * Remove items
   * Update stock
