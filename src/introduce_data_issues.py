
import csv
import json
import random
import copy
from pathlib import Path

random.seed(42)

BASE_DIR = Path(__file__).resolve().parent.parent

CLEAN_DIR = BASE_DIR / "data" / "clean"
DIRTY_DIR = BASE_DIR / "data" / "dirty"

DIRTY_DIR.mkdir(parents=True, exist_ok=True)


# ---------------- LOAD FUNCTIONS ----------------

def load_csv(file_path):
    with open(file_path, "r", encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def load_json(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


# ---------------- SAVE FUNCTIONS ----------------

def save_csv(dataset, file_path):
    if not dataset:
        return

    with open(file_path, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=dataset[0].keys())
        writer.writeheader()
        writer.writerows(dataset)


def save_json(dataset, file_path):
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(dataset, file, indent=4)


# ---------------- CORRUPTION FUNCTIONS ----------------

def introduce_missing_emails(customers, number_of_records=50):
    selected = random.sample(customers, number_of_records)

    for customer in selected:
        customer["email"] = ""

    return customers


def introduce_invalid_prices(products, number_of_records=20):
    selected = random.sample(products, number_of_records)

    for product in selected:
        product["price"] = "-100"

    return products


def introduce_invalid_order_statuses(orders, number_of_records=30):
    selected = random.sample(orders, number_of_records)

    for order in selected:
        order["status"] = "unknown_status"

    return orders


def introduce_invalid_subtotals(order_items, number_of_records=50):
    selected = random.sample(order_items, number_of_records)

    for item in selected:
        item["subtotal"] = str(float(item["subtotal"]) + 100)

    return order_items


def introduce_invalid_payment_amounts(payments, number_of_records=25):
    selected = random.sample(payments, number_of_records)

    for payment in selected:
        payment["amount"] = -100

    return payments


def introduce_invalid_customer_references(events, customers, number_of_records=40):
    selected = random.sample(events, number_of_records)

    for event in selected:
        event["customer_id"] = 9999999

    return events


# ---------------- MAIN EXECUTION ----------------

customers = copy.deepcopy(load_csv(CLEAN_DIR / "customers.csv"))
products = copy.deepcopy(load_csv(CLEAN_DIR / "products.csv"))
orders = copy.deepcopy(load_csv(CLEAN_DIR / "orders.csv"))
order_items = copy.deepcopy(load_csv(CLEAN_DIR / "order_items.csv"))

payments = copy.deepcopy(load_json(CLEAN_DIR / "payments.json"))
customer_events = copy.deepcopy(load_json(CLEAN_DIR / "customer_events.json"))


# Introduce issues

customers = introduce_missing_emails(customers)
products = introduce_invalid_prices(products)
orders = introduce_invalid_order_statuses(orders)
order_items = introduce_invalid_subtotals(order_items)
payments = introduce_invalid_payment_amounts(payments)

customer_events = introduce_invalid_customer_references(
    customer_events,
    customers
)


# Export dirty datasets

save_csv(customers, DIRTY_DIR / "customers.csv")
save_csv(products, DIRTY_DIR / "products.csv")
save_csv(orders, DIRTY_DIR / "orders.csv")
save_csv(order_items, DIRTY_DIR / "order_items.csv")

save_json(payments, DIRTY_DIR / "payments.json")
save_json(customer_events, DIRTY_DIR / "customer_events.json")


print("Data corruption completed successfully.")
print("Dirty datasets saved to:", DIRTY_DIR)
