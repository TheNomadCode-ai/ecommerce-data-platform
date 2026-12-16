from pyspark.sql import functions as F
def create_gold_sales(silver_orders_df, silver_order_items_df, silver_customers_df, silver_products_df):
    gold_sales_df = silver_orders_df.join(silver_order_items_df, on = "order_id", how = "inner")
    gold_sales_df = gold_sales_df.withColumn("sales_amount", F.round(F.col("quantity") * F.col("unit_price"), 2))
    gold_sales_df = gold_sales_df.join(silver_customers_df, on = "customer_id", how = "inner")
    gold_sales_df = gold_sales_df.join(silver_products_df, on = "product_id", how = "inner")
    gold_sales_df = gold_sales_df.select(
        "order_item_id",
        "order_id",
        "order_date",
        "customer_id",
        "first_name",
        "last_name",
        "product_id",
        "product_name",
        "category",
        "quantity",
        "unit_price",
        "sales_amount",
        "status"
    )
    return gold_sales_df

def create_gold_layer(gold_sales_df):
    product_sales_df = create_product_sales(gold_sales_df)
    category_sales_df = create_category_sales(gold_sales_df)
    daily_sales_df = create_daily_sales(gold_sales_df)
    return {"sales": gold_sales_df,"product_sales": product_sales_df, "category_sales": category_sales_df, "daily_sales": daily_sales_df}

def create_product_sales(gold_sales_df):
    product_sales_df = gold_sales_df.groupBy("product_id", "product_name", "category").agg(
        F.sum("quantity").alias("total_quantity_sold"),
        F.sum("sales_amount").alias("total_revenue"),
        F.count("order_item_id").alias("total_order_items")
    ). orderBy(F.desc("total_revenue"))
    return product_sales_df

def create_category_sales(gold_sales_df):
    category_sales_df = gold_sales_df.groupBy("category").agg(
        F.sum("quantity").alias("total_quantity_sold"),
        F.sum("sales_amount").alias("total_revenue"),
        F.count("order_item_id").alias("total_order_items")
    ).orderBy(F.desc("total_revenue"))
    return category_sales_df

def create_daily_sales(gold_sales_df):
    date_sales_df = gold_sales_df.withColumn(
        "order_date", F.to_date(F.col("order_date"), "yyyy-MM-dd")
    )
    date_sales_df = date_sales_df.groupBy("order_date").agg(
        F.sum("quantity").alias("total_quantity_sold"),
        F.sum("sales_amount").alias("total_revenue"),
        F.count("order_item_id").alias("total_order_items")
    ).orderBy(F.desc("order_date"))
    return date_sales_df