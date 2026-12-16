import csv
import json
from pathlib import Path
def load_dataset(file_path):
    if Path(file_path).suffix == ".csv":
        with open(file_path, mode="r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            return [row for row in reader]
    elif Path(file_path).suffix == ".json":
        with open(file_path, mode="r", encoding="utf-8") as file:
            return json.load(file)
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "dirty"
QUARANTINE_DIR = BASE_DIR / "data" / "quarantine"
QUARANTINE_DIR.mkdir(parents=True, exist_ok=True)

customers = load_dataset(DATA_DIR / "customers.csv")
products = load_dataset(DATA_DIR / "products.csv")
orders = load_dataset(DATA_DIR / "orders.csv")
order_items = load_dataset(DATA_DIR / "order_items.csv")
payments = load_dataset(DATA_DIR / "payments.json")
customer_events = load_dataset(DATA_DIR / "customer_events.json")


def profile_dataset(dataset, dataset_name):
    print(f"\n{'=' * 40}")
    print(f"DATASET: {dataset_name}")
    print(f"{'=' * 40}")

    print(f"Total records: {len(dataset)}")

    if not dataset:
        print("Dataset is empty.")
        return

    columns = dataset[0].keys()

    print("\nColumns:")
    for column in columns:
        print(column)

    print("\nMissing values:")
    for column in columns:
        missing_count = sum(
            1 for record in dataset
            if record.get(column) in ("", None)
        )
        print(f"{column}: {missing_count}")

# profile_dataset(customers, "Customers")
# profile_dataset(products, "Products")
# profile_dataset(orders, "Orders")
# profile_dataset(order_items, "Order Items")
# profile_dataset(payments, "Payments")
# profile_dataset(customer_events, "Customer Events")


def check_duplicates(dataset, primary_key ,dataset_name):
    print(f"\n{'=' * 40}")
    print(f"DATASET: {dataset_name}")
    print(f"{'=' * 40}")
    print(f"Total records: {len(dataset)}")
    if not dataset:
        print("Dataset is empty. you dumbo")
        return
    list_of_keys = []
    for row in dataset:
        list_of_keys.append(row[primary_key])
    originals = set(list_of_keys)
    duplicated = len(list_of_keys) - len(originals)
    print(f"Number of duplicates: {duplicated}")
    print(f"Number of unique records: {len(originals)}")


# check_duplicates(customers, "customer_id", "Customers")
# check_duplicates(products, "product_id", "Products")
# check_duplicates(orders, "order_id", "Orders")
# check_duplicates(order_items, "order_item_id", "Order Items")
# check_duplicates(payments, "payment_id", "Payments")
# check_duplicates(customer_events, "event_id", "Customer Events")

# now we will be looking more into referential integrity 
# we will see to it that the foreign keys are in fact referenced by primary keys



def check_foreign_keys(
    child_dataset,
    foreign_key,
    parent_dataset,
    primary_key,
    relationship_name
):
    # Normalize parent primary keys
    valid_parent_keys = {
        str(row[primary_key]) for row in parent_dataset
    }

    count = 0

    # Check child foreign keys
    for row in child_dataset:
        if str(row[foreign_key]) not in valid_parent_keys:
            count += 1

    print(
        f"Number of invalid foreign key references "
        f"in {relationship_name}: {count}"
    )

# check_foreign_keys(
#     orders, "customer_id",
#     customers, "customer_id",
#     "Orders -> Customers"
# )

# check_foreign_keys(
#     order_items, "order_id",
#     orders, "order_id",
#     "Order Items -> Orders"
# )

# check_foreign_keys(
#     order_items, "product_id",
#     products, "product_id",
#     "Order Items -> Products"
# )

# check_foreign_keys(
#     payments, "order_id",
#     orders, "order_id",
#     "Payments -> Orders"
# )

# check_foreign_keys(
#     customer_events, "customer_id",
#     customers, "customer_id",
#     "Customer Events -> Customers"
# )

def check_invalid_prices(products):
    if not products:
        print("Products dataset is empty")
        return
    count = 0
    for product in products:
        if float(product["price"]) <=0:
            count +=1
    print(f"Number of products with invalid prices: {count}")

def check_invalid_stock(products):
    if not products:
        print("Products dataset is empty")
        return
    count = 0
    for product in products:
        if int(product["stock_quantity"]) < 0:
            count +=1
    print(f"Number of products with invalid stock quantities: {count}")

def check_invalid_order_statuses(orders):
    if not orders:
        print("Orders dataset is empty")
        return
    valid_statuses = {
        "pending",
        "processing",
        "shipped",
        "delivered",
        "cancelled"
    }
    count = 0
    for order in orders:
        if order["status"] not in valid_statuses:
            count +=1
    print(f"Number of orders with invalid statuses: {count}")

def check_invalid_payment_amounts(payments):
    if not payments:
        print("Payments dataset is empty")
        return
    count = 0
    for payment in payments:
        if float(payment["amount"]) <= 0:
            count += 1   
    print(f"Number of payments with invalid amounts: {count}")

def check_invalid_subtotals(order_items):
    if not order_items:
        print("Order items dataset is empty")
        return

    count = 0

    for item in order_items:
        quantity = int(item["quantity"])
        unit_price = float(item["unit_price"])
        stored_subtotal = float(item["subtotal"])

        calculated_subtotal = quantity * unit_price

        if abs(stored_subtotal - calculated_subtotal) > 0.01:
            count += 1

    print(f"Number of order items with invalid subtotals: {count}")
print("\n========== BUSINESS RULE VALIDATION ==========")

# check_invalid_prices(products)

# check_invalid_stock(products)

# check_invalid_order_statuses(orders)

# check_invalid_payment_amounts(payments)

# check_invalid_subtotals(order_items)

# profile_dataset(customers, "Customers")

# check_foreign_keys(
#     customer_events,
#     "customer_id",
#     customers,
#     "customer_id",
#     "Customer Events -> Customers"
# )

def validate_customers(customers):
    valid_records = []
    rejected_records = []

    for customer in customers:
        if not customer["email"].strip():
            rejected_customer = customer.copy()
            rejected_customer["rejection_reason"] = "missing_email"

            rejected_records.append(rejected_customer)
        else:
            valid_records.append(customer)

    return valid_records, rejected_records
valid_customers, rejected_customers = validate_customers(customers)

print("Valid customers:", len(valid_customers))
print("Rejected customers:", len(rejected_customers))

print("Sample rejection:")
print(rejected_customers[0])

def save_quarantine_csv(rejected_records, file_path):
    if not rejected_records:
        print("No rejected records wow")
        return
    with open (file_path, "w", newline = "", encoding = "utf-8") as file:
        writer =csv.DictWriter(file, fieldnames = rejected_records[0].keys())
        writer.writeheader()
        writer.writerows(rejected_records)


save_quarantinedcsv = save_quarantine_csv(rejected_customers, QUARANTINE_DIR / "rejected_customers.csv")

def generate_validation_report(
    dataset_name,
    total_records,
    valid_records,
    rejected_records
):
    if total_records == 0:
        rejection_rate = 0
    else:
        rejection_rate = (rejected_records / total_records) * 100

    print("\n========== VALIDATION REPORT ==========")
    print(f"Dataset: {dataset_name}")
    print(f"Total records: {total_records}")
    print(f"Valid records: {valid_records}")
    print(f"Rejected records: {rejected_records}")
    print(f"Rejection rate: {rejection_rate:.2f}%")
    print("=======================================")
generate_validation_report(
    "Customers",
    len(customers),
    len(valid_customers),
    len(rejected_customers)
)
