from ingestion import ingest_dataframes
from pathlib import Path


# Project paths
BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "data"
PYSPARK_OUTPUT_DIR = DATA_DIR / "pyspark_output"
BRONZE_DIR = PYSPARK_OUTPUT_DIR / "bronze"
def create_bronze_layer(spark):
    customer_df = ingest_dataframes("customers.csv", spark)
    payments_df = ingest_dataframes("payments.json", spark)
    customer_events_df = ingest_dataframes("customer_events.json", spark)
    orders_df = ingest_dataframes("orders.csv", spark)
    products_df = ingest_dataframes("products.csv", spark)
    order_items_df = ingest_dataframes("order_items.csv", spark)


    return {
        "customers": customer_df,
        "payments": payments_df,
        "customer_events": customer_events_df,
        "orders": orders_df,
        "products": products_df,
        "order_items": order_items_df
    }

def save_bronze_layer(bronze_data):
        for name, df in bronze_data.items():
              output_path = BRONZE_DIR /name
              df.write.mode("overwrite").parquet(str(output_path))
              print(f"Saved {name} to {output_path}")