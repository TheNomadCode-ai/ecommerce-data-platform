
from pyspark.sql import functions as F
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "data"
PYSPARK_OUTPUT_DIR = DATA_DIR / "pyspark_output"
SILVER_DIR = PYSPARK_OUTPUT_DIR / "silver"

def create_silver_customers(bronze_customers_df):
    customers_df = (
        bronze_customers_df
        .withColumn("customer_id", F.col("customer_id").cast("int"))
        .withColumn("age", F.col("age").cast("int"))
        .withColumn("created_at", F.to_timestamp(F.col("created_at")))
    )

    silver_customers_df = customers_df.filter(
        (F.col("email").isNotNull()) &
        (F.col("age") >= 18)
    )

    rejected_customers_df = customers_df.filter(
        (F.col("email").isNull()) |
        (F.col("age") < 18) |
        (F.col("age").isNull())
    )

    return silver_customers_df, rejected_customers_df


def create_silver_products(bronze_products_df):
    products_df = (
        bronze_products_df
        .withColumn("product_id", F.col("product_id").cast("int"))
        .withColumn("price", F.col("price").cast("double"))
        .withColumn("created_at", F.to_timestamp(F.col("created_at")))
        .withColumn("stock_quantity", F.col("stock_quantity").cast("int"))
    )

    silver_products_df = products_df.filter(
        (F.col("price").isNotNull()) &
        (F.col("price") > 0) &
        (F.col("stock_quantity").isNotNull()) &
        (F.col("stock_quantity") >= 0)
    )

    rejected_products_df = products_df.filter(
        (F.col("price").isNull()) |
        (F.col("price") <= 0) |
        (F.col("stock_quantity").isNull()) |
        (F.col("stock_quantity") < 0)
    )

    return silver_products_df, rejected_products_df


def create_silver_orders(bronze_orders_df):
    orders_df = (
        bronze_orders_df
        .withColumn("order_id", F.col("order_id").cast("int"))
        .withColumn("customer_id", F.col("customer_id").cast("int"))
        .withColumn("order_date", F.to_timestamp(F.col("order_date")))
        .withColumn("total_amount", F.col("total_amount").cast("double"))
    )

    valid_statuses = [
        "pending",
        "processing",
        "shipped",
        "delivered",
        "cancelled"
    ]

    silver_orders_df = orders_df.filter(
        (F.col("order_id").isNotNull()) &
        (F.col("customer_id").isNotNull()) &
        (F.col("order_date").isNotNull()) &
        (F.col("total_amount").isNotNull()) &
        (F.col("total_amount") > 0) &
        (F.col("status").isin(valid_statuses))
    )

    rejected_orders_df = orders_df.filter(
        (F.col("order_id").isNull()) |
        (F.col("customer_id").isNull()) |
        (F.col("order_date").isNull()) |
        (F.col("total_amount").isNull()) |
        (F.col("total_amount") <= 0) |
        (F.col("status").isNull()) |
        (~F.col("status").isin(valid_statuses))
    )

    return silver_orders_df, rejected_orders_df


def create_silver_order_items(bronze_order_items_df):
    order_items_df = (
        bronze_order_items_df
        .withColumn("order_item_id", F.col("order_item_id").cast("int"))
        .withColumn("order_id", F.col("order_id").cast("int"))
        .withColumn("product_id", F.col("product_id").cast("int"))
        .withColumn("quantity", F.col("quantity").cast("int"))
        .withColumn("unit_price", F.col("unit_price").cast("double"))
        .withColumn("subtotal", F.col("subtotal").cast("double"))
    )

    silver_order_items_df = order_items_df.filter(
        (F.col("order_item_id").isNotNull()) &
        (F.col("order_id").isNotNull()) &
        (F.col("product_id").isNotNull()) &
        (F.col("quantity").isNotNull()) &
        (F.col("quantity") > 0) &
        (F.col("unit_price").isNotNull()) &
        (F.col("unit_price") > 0) &
        (F.col("subtotal").isNotNull()) &
        (F.col("subtotal") > 0)
    )

    rejected_order_items_df = order_items_df.filter(
        (F.col("order_item_id").isNull()) |
        (F.col("order_id").isNull()) |
        (F.col("product_id").isNull()) |
        (F.col("quantity").isNull()) |
        (F.col("quantity") <= 0) |
        (F.col("unit_price").isNull()) |
        (F.col("unit_price") <= 0) |
        (F.col("subtotal").isNull()) |
        (F.col("subtotal") <= 0)
    )

    return silver_order_items_df, rejected_order_items_df


def create_silver_payments(bronze_payments_df):
    payments_df = (
        bronze_payments_df
        .withColumn("payment_id", F.col("payment_id").cast("int"))
        .withColumn("order_id", F.col("order_id").cast("int"))
        .withColumn("payment_date", F.to_timestamp(F.col("payment_date")))
        .withColumn("amount", F.col("amount").cast("double"))
    )

    silver_payments_df = payments_df.filter(
        (F.col("payment_id").isNotNull()) &
        (F.col("order_id").isNotNull()) &
        (F.col("payment_date").isNotNull()) &
        (F.col("amount").isNotNull()) &
        (F.col("amount") > 0)
    )

    rejected_payments_df = payments_df.filter(
        (F.col("payment_id").isNull()) |
        (F.col("order_id").isNull()) |
        (F.col("payment_date").isNull()) |
        (F.col("amount").isNull()) |
        (F.col("amount") <= 0)
    )

    return silver_payments_df, rejected_payments_df


def create_silver_customer_events(bronze_customer_events_df):
    customer_events_df = (
        bronze_customer_events_df
        .withColumn("event_id", F.col("event_id").cast("int"))
        .withColumn("customer_id", F.col("customer_id").cast("int"))
        .withColumn("event_timestamp", F.to_timestamp(F.col("event_timestamp")))
    )

    silver_customer_events_df = customer_events_df.filter(
        (F.col("event_id").isNotNull()) &
        (F.col("customer_id").isNotNull()) &
        (F.col("event_timestamp").isNotNull()) &
        (F.col("event_type").isNotNull())
    )

    rejected_customer_events_df = customer_events_df.filter(
        (F.col("event_id").isNull()) |
        (F.col("customer_id").isNull()) |
        (F.col("event_timestamp").isNull()) |
        (F.col("event_type").isNull())
    )

    return silver_customer_events_df, rejected_customer_events_df

def save_silver_layer(silver_data):
    for name, (valid_df, rejected_df) in silver_data.items():
        valid_output_path = SILVER_DIR / name
        rejected_output_path = SILVER_DIR / f"rejected_{name}"
        valid_df.write.mode("overwrite").parquet(str(valid_output_path))
        rejected_df.write.mode("overwrite").parquet(str(rejected_output_path))
        print(f"Saved {name} to {valid_output_path}")
        print(f"Saved rejected {name} to {rejected_output_path}")
