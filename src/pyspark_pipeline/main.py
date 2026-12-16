
from pyspark.sql import SparkSession
from pyspark.sql import functions as F
from bronze import create_bronze_layer
from silver import (
    create_silver_customers,
    create_silver_products,
    create_silver_orders,
    create_silver_order_items,
    create_silver_payments,
    create_silver_customer_events,
    save_silver_layer
)
from gold import create_gold_sales, create_gold_layer


def main():
    spark = (
        SparkSession.builder
        .appName("EcommerceDataPlatform")
        .master("local[*]")
        .config("spark.driver.host", "127.0.0.1")
        .config("spark.driver.bindAddress", "127.0.0.1")
        .getOrCreate()
    )

    try:
        # BRONZE LAYER
        bronze_data = create_bronze_layer(spark)
        bronze_data["order_items"].printSchema() 
        silver_data = {}

        silver_data["customers"] = create_silver_customers(
            bronze_data["customers"]
        )

        silver_data["products"] = create_silver_products(
            bronze_data["products"]
        )

        silver_data["orders"] = create_silver_orders(
            bronze_data["orders"]
        )

        silver_data["order_items"] = create_silver_order_items(
            bronze_data["order_items"]
        )

        silver_data["payments"] = create_silver_payments(
            bronze_data["payments"]
        )

        silver_data["customer_events"] = create_silver_customer_events(
            bronze_data["customer_events"]
        )

        # VALIDATION COUNTS
        # for name, (valid_df, rejected_df) in silver_data.items():
        #     print(f"\n--- {name.upper()} ---")
        #     print(f"Valid records: {valid_df.count()}")
        #     print(f"Rejected records: {rejected_df.count()}")
        # save_silver_layer(silver_data)
        gold_sales_df = create_gold_sales(
            silver_data["orders"][0],
            silver_data["order_items"][0],
            silver_data["customers"][0],
            silver_data["products"][0]
        )
        gold_data = create_gold_layer(gold_sales_df)
        for name, df in gold_data.items():
             print(f"\n--- GOLD: {name.upper()} ---")
             df.printSchema()
             df.show(5, truncate=False)
             print("Total rows:", df.count())

        # gold_sales_df.printSchema()
        # gold_sales_df.show(5, truncate=False)
        # print("Total rows:", gold_sales_df.count())
       

    finally:
        spark.stop()


if __name__ == "__main__":
    main()

