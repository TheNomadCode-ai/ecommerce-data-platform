
import json
from os import path
import random
import csv
from datetime import datetime, timedelta
from pathlib import Path


def generate_customers(num_customers):
    customers = []
    today = datetime.now()

    first_names = ["Sushan", "Asha", "Raja", "Maya", "Arjun"]
    last_names = ["Khanal", "Sharma", "Thapa", "Gurung", "Rai"]

    for i in range(num_customers):
        name = random.choice(first_names)
        surname = random.choice(last_names)
        age = random.randint(18, 60)
        days_ago = random.randint(0, 365)

        customer = {
            "customer_id": i + 1,
            "first_name": name,
            "last_name": surname,
            "age": age,
            "email": f"{name}_{surname}_{i+1}@example.com",
            "created_at": today - timedelta(days=days_ago)
        }

        customers.append(customer)

    return customers


# # Generate customers
customers = generate_customers(1000)

# # Resolve project directory and create output directory
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

file_path = DATA_DIR / "customers.csv"

# Export customers to CSV
fieldnames = [
    "customer_id",
    "first_name",
    "last_name",
    "age",
    "email",
    "created_at"
]

with open(file_path, mode="w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(customers)

# Verify exported records
with open(file_path, mode="r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    count = sum(1 for row in reader)

print(f"Successfully generated {count} customers.")
print(f"File location: {file_path}")

def generate_products(num_products):
    products = []
    product_names = [
    "Laptop", "Mouse", "Keyboard",
    "Monitor", "Headphones", "Smartphone",
    "Tablet", "Charger", "Webcam", "Speaker"
                   ]

    categories = [
    "Electronics", "Accessories",
    "Computers", "Mobile"
     ]
    i=0
    today = datetime.now()

    for i in range(num_products):
        product_name = random.choice(product_names)
        category = random.choice(categories)
        price = round(random.uniform(10,2000),2)
        product = {
            "product_id" : i + 1,
            "product_name": product_name,
            "category": category,
            "price" : price,
            "created_at": today - timedelta(days=random.randint(0, 365)),
            "stock_quantity": random.randint(0, 500)
        }
        products.append(product)
    return products
products = generate_products(200)
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)
file_path = DATA_DIR / "products.csv"
fieldnames = ["product_id", "product_name", "category", "price", "created_at", "stock_quantity"]
with open(file_path, mode="w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(products)

# Verify exported records
with open(file_path, mode="r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    count = sum(1 for row in reader)
print(f"Successfully generated {count} products.")
print(f"File location: {file_path}")
products = generate_products(200)

def generate_orders(num_orders, num_customers):
    orders = []
    today = datetime.now()
    for i in range(num_orders):
        orderz={
            "order_id": i + 1,
            "customer_id": random.randint(1, num_customers),
            "order_date": today - timedelta(days=random.randint(0, 365)),
            "total_amount": round(random.uniform(20, 5000), 2),
            "status": random.choice(["pending", "processing", "shipped", "delivered", "cancelled"])
        }
        orders.append(orderz)
    return orders
orders = generate_orders(5000, 1000)
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)
file_path = DATA_DIR / "orders.csv"
fieldnames = ["order_id", "customer_id", "order_date", "total_amount", "status"]
with open(file_path, mode="w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(orders)

# Verify exported records
with open(file_path, mode="r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    count = sum(1 for row in reader)
print(f"Successfully generated {count} orders.")
print(f"File location: {file_path}")



def generate_order_items(num_items, num_orders, products):
    order_items = []

    for i in range(num_items):
        product = random.choice(products)
        quantity = random.randint(1, 5)

        unit_price = float(product["price"])
        subtotal = round(quantity * unit_price, 2)

        # Introduce 50 invalid subtotals
        if i < 50:
            subtotal = -abs(subtotal)

        order_item = {
            "order_item_id": i + 1,
            "order_id": random.randint(1, num_orders),
            "product_id": product["product_id"],
            "quantity": quantity,
            "unit_price": unit_price,
            "subtotal": subtotal
        }

        order_items.append(order_item)

    return order_items


# Generate products first if not already generated


# Generate order items
order_items = generate_order_items(10000, 5000, products)

# Define output path
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

file_path = DATA_DIR / "order_items.csv"

# Export to CSV
fieldnames = [
    "order_item_id",
    "order_id",
    "product_id",
    "quantity",
    "unit_price",
    "subtotal"
]

with open(file_path, mode="w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(order_items)

# Verify exported records
with open(file_path, mode="r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    count = sum(1 for row in reader)

print(f"Successfully generated {count} order items.")
print(f"File location: {file_path}")
def generate_payment(num_payments, orders):
    payments = []
    methods = ["credit_card", "paypal", "bank_transfer", "cash_on_delivery"]
    for i in range(num_payments):
        order = random.choice(orders)
        payment = {
            "payment_id" : i+1,
            "order_id" : order["order_id"],
            "payment_method" : random.choice(methods),
            "payment_status": random.choice([
                                            "successful",
                                             "pending",
                                             "refunded",
                                             "failed"]),
            "amount" : order["total_amount"],
            "payment_date": (
    datetime.now() - timedelta(days=random.randint(0, 365))
).isoformat(),
            "transaction_details" : {
                  "transaction_id": f"TXN{random.randint(100000, 999999)}",
                  "currency": random.choice(["USD", "EUR", "GBP", "INR"])
            }
        }
        payments.append(payment)
    return payments
payments = generate_payment(5000, orders)
# Define output path
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

file_path = DATA_DIR / "payments.json"
print(type(payments[0]["payment_date"]))

for i, payment in enumerate(payments):
    for key, value in payment.items():
        if isinstance(value, datetime):
            print(f"Datetime found at payment {i}, field: {key}")

        if isinstance(value, dict):
            for nested_key, nested_value in value.items():
                if isinstance(nested_value, datetime):
                    print(f"Datetime found at payment {i}, field: {nested_key}")
# Export to JSON
with open(file_path, mode="w", encoding="utf-8") as file:
    json.dump(payments, file, indent=4)

print(f"Successfully generated {len(payments)} payments.")
print(f"File location: {file_path}")

def generate_customer_events(num_events, customers, products):
    events = []
    for i in range(num_events):
        customer  = random.choice(customers)
        product = random.choice(products)
        device_type = random.choice(["desktop", "mobile", "tablet"])
        event = {
                 "event_id" : i+1,
                 "customer_id" : customer["customer_id"],
                 "event_type" : random.choice([	"page_view", "product_view", "add_to_cart", "remove_from_cart", "purchase", "search" ]),
                 "device_type" : device_type,
                 "event_timestamp" : (
                     datetime.now() - timedelta(days=random.randint(0, 365))
                 ).isoformat(),
                 "event_data" : {
                     "product_id" : product["product_id"],
                     "page" : f"products/{device_type}"
                 }
        }
        events.append(event)
    return events
       
customer_events = generate_customer_events(15000, customers, products)
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

file_path = DATA_DIR / "customer_events.json"
with open(file_path, mode="w", encoding="utf-8") as file:
    json.dump(customer_events, file, indent=4)	

with open(file_path, mode="r", encoding="utf-8") as file:
    loaded_events = json.load(file)

print(f"Successfully generated {len(loaded_events)} events.")
print("First event:", loaded_events[0])
