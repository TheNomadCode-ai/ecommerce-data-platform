
from pyspark.sql import SparkSession
from pathlib import Path


# Project paths
BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "data"
DIRTY_DIR = DATA_DIR / "dirty"


# Create Spark session
spark = (
    SparkSession.builder
    .appName("EcommerceDataPlatform")
    .master("local[*]")
    .config("spark.driver.host", "127.0.0.1")
    .config("spark.driver.bindAddress", "127.0.0.1")
    .getOrCreate()
)


# Reusable ingestion function
def ingest_dataframes(filepath, spark):

    filepath = DIRTY_DIR / str(filepath)

    if str(filepath).endswith(".csv"):
        return spark.read.csv(
            str(filepath),
            header=True,
            inferSchema=False # we are deliberately storing the values as strings in our bronze layer
        )

    elif str(filepath).endswith(".json"):
        return spark.read.option(
            "multiline", "true"
        ).json(str(filepath))

    else:
        raise ValueError(
            f"Unsupported file format: {filepath}"
        )



customer_df = ingest_dataframes("customers.csv", spark)
payments_df = ingest_dataframes("payments.json", spark)
customer_events_df = ingest_dataframes("customer_events.json", spark)
orders_df = ingest_dataframes("orders.csv", spark)
products_df = ingest_dataframes("products.csv", spark)
order_items_df = ingest_dataframes("order_items.csv", spark)













# Verify results


# customer_df.show(5, truncate=False)
# payments_df.show(5, truncate=False)


