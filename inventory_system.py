import json
import logging
from datetime import datetime


def add_item(stock, item="default", qty=0, logs=None):
    if not item:
        return
    if logs is None:
        logs = []
    stock[item] = stock.get(item, 0) + qty
    logs.append(f"{datetime.now()}: Added {qty} of {item}")


def remove_item(stock, item, qty):
    if item in stock:
        stock[item] -= qty
        if stock[item] <= 0:
            del stock[item]


def get_qty(stock, item):
    return stock.get(item, 0)


def load_data(file="inventory.json"):
    try:
        with open(file, "r", encoding="utf-8") as f:
            stock = json.load(f)
        logging.info("Inventory data loaded successfully")
        return stock
    except FileNotFoundError:
        logging.warning("No existing inventory file found, starting fresh")
        return {}
    except json.JSONDecodeError:
        logging.error("Error decoding JSON file")
        return {}


def save_data(stock, file="inventory.json"):
    try:
        with open(file, "w", encoding="utf-8") as f:
            json.dump(stock, f, indent=4)
        logging.info("Inventory data saved successfully")
    except IOError as e:
        logging.error("Error saving data: %s", e)


def print_data(stock):
    print("--- Items Report ---")
    for item, qty in stock.items():
        print(f"{item} -> {qty}")
    print("--------------------")


def check_low_items(stock, threshold=5):
    return [item for item, qty in stock.items() if qty < threshold]


def main():
    inventory_logs = []
    stock_data = load_data()

    add_item(stock_data, "apple", 10, inventory_logs)
    add_item(stock_data, "banana", 4, inventory_logs)
    remove_item(stock_data, "apple", 3)
    remove_item(stock_data, "orange", 1)

    print(f"Apple stock: {get_qty(stock_data, 'apple')}")
    print(f"Low items: {check_low_items(stock_data)}")

    print_data(stock_data)
    save_data(stock_data)

    print("\nLogs:")
    for log_entry in inventory_logs:
        print(log_entry)


if __name__ == "__main__":
    main()
