
import csv
from pathlib import Path
from db_connection import get_connection
from psycopg2 import _json
import json

BASE_DIR = Path(__file__).resolve().parent.parent


def load_csv_to_postgres(file_path, table_name, columns):

    records = []

    # Read CSV
    with open(file_path, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            record = tuple(row[column] for column in columns)
            records.append(record)

    conn = get_connection()
    cursor = conn.cursor()

    try:
        column_names = ", ".join(columns)
        placeholders = ", ".join(["%s"] * len(columns))

        sql = f"""
            INSERT INTO {table_name} ({column_names})
            VALUES ({placeholders})
        """

        cursor.executemany(sql, records)

        conn.commit()

        print(f"Successfully loaded {len(records)} records into {table_name}")

    except Exception:
        conn.rollback()
        raise

    finally:
        cursor.close()
        conn.close()


import json
from psycopg2.extras import Json


def load_json_to_postgres(file_path, table_name, columns):

    records = []

    # Read JSON file
    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    # Convert dictionaries into tuples
    for row in data:
        values = []

        for column in columns:
            if column in ("transaction_details", "event_data"):
                value = Json(row[column])
            else:
                value = row[column]

            values.append(value)

        records.append(tuple(values))

    conn = get_connection()
    cursor = conn.cursor()

    try:
        column_names = ", ".join(columns)
        placeholders = ", ".join(["%s"] * len(columns))

        sql = f"""
            INSERT INTO {table_name} ({column_names})
            VALUES ({placeholders})
        """

        cursor.executemany(sql, records)

        conn.commit()

        print(
            f"Successfully loaded {len(records)} records "
            f"into {table_name}"
        )

    except Exception:
        conn.rollback()
        raise

    finally:
        cursor.close()
        conn.close()


if __name__ == "__main__":

    # load_csv_to_postgres(
    #     BASE_DIR / "data" / "dirty" / "customers.csv",
    #     "bronze.customers",
    #     ["customer_id", "first_name", "last_name", "age", "email", "created_at"]
    # )

    # load_csv_to_postgres(
    #     BASE_DIR / "data" / "dirty" / "products.csv",
    #     "bronze.products",
    #     ["product_id", "product_name", "category", "price", "created_at", "stock_quantity"]
    # )

    # load_csv_to_postgres(
    #     BASE_DIR / "data" / "dirty" / "orders.csv",
    #     "bronze.orders",
    #     ["order_id", "customer_id", "order_date", "total_amount", "status"]
    # )

    # load_csv_to_postgres(
    #     BASE_DIR / "data" / "dirty" / "order_items.csv",
    #     "bronze.order_items",
    #     ["order_item_id", "order_id", "product_id", "quantity", "unit_price", "subtotal"]
    # )
    load_json_to_postgres(
    BASE_DIR / "data" / "dirty" / "payments.json",
    "bronze.payments",
    [
        "payment_id",
        "order_id",
        "payment_method",
        "payment_status",
        "amount",
        "payment_date",
        "transaction_details"
    ])
#     load_json_to_postgres(
#     BASE_DIR / "data" / "dirty" / "customer_events.json",
#     "bronze.customer_events",
#     [
#         "event_id",
#         "customer_id",
#         "event_type",
#         "device_type",
#         "event_timestamp",
#         "event_data"
#     ]
# )
