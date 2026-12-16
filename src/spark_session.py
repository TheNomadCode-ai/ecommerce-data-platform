from pyspark.sql import SparkSession 
from pyspark.sql import functions as F
from pathlib import Path
from pyspark.sql.window import Window
from pyspark.sql.types import StructType, StructField, StringType, IntegerType, DoubleType, TimestampType
spark= SparkSession.builder.appName("EcommerceDataPlatform").getOrCreate()
BASE_DIR = Path(__file__).parent.parent.resolve()
DATA_DIR = BASE_DIR / "data"
CLEAN_DIR = DATA_DIR / "clean"
DIRTY_DIR = DATA_DIR / "dirty"
QUARANTINE_DIR = DATA_DIR / "quarantine"
PARQUET_DIR = BASE_DIR / "data" / "parquet"
order_filepath = DIRTY_DIR / "orders.csv"
customer_filepath = DIRTY_DIR / "customers.csv"
payment_filepath = DIRTY_DIR / "payments.json"
event_filepath = DIRTY_DIR / "customer_events.json"
customerparquet_filepath = PARQUET_DIR / "sample_customers.parquet"
partioned_customer_filepath = PARQUET_DIR / "customers_by_country"
# order_df = spark.read.csv(str(order_filepath), header=True, inferSchema=True)
sample_customer_df = spark.read.parquet(str(customerparquet_filepath))
sample_customer_df.write.partitionBy("country").parquet(str(partioned_customer_filepath), mode="overwrite")




        
# sample_customer_df.printSchema()

# sample_customer_df.show(truncate=False)

print("Total records:", sample_customer_df.count())
# customer_df = spark.read.csv(str(customer_filepath), header=True, inferSchema=True)
# print("Customer count:", customer_df.count())
# print("Customer partitions:", customer_df.rdd.getNumPartitions())
# print("Output path:", customerparquet_filepath)

# customer_df.write \
#     .mode("overwrite") \
#     .parquet(str(customerparquet_filepath))

# print("Write completed!")

# print(list(customerparquet_filepath.iterdir()))

# customer_df = customer_df.withColumn(
#     "first_name_upper" , F.upper(F.col("first_name"))
# )




















# customer_schema = StructType([
#     StructField("customer_id", IntegerType(), True),
#     StructField("first_name", StringType(), True),
#     StructField("last_name", StringType(), True), 
#     StructField("age", IntegerType(), True),    
#     StructField("email", StringType(), True),
#     StructField("created_at", TimestampType(), True),
#     StructField("country", StringType(), True)
# ])

# customers_df= (spark.read.schema(customer_schema).option("header", True).csv(str(customer_filepath)))
# customers_df.printSchema()
# customers_df.show(5, truncate=False)


# batch1_df = customer_df.select("customer_id", "first_name", "last_name", "age")
# batch2_df = customer_df.select("age", "last_name", "customer_id", "first_name")
# batch3_df = batch1_df.unionByName(batch2_df)

# payment_df = spark.read.option("multiLine", True).json(str(payment_filepath))
# batch1_df = customer_df.filter(F.col("age") < 30)
# batch2_df = customer_df.filter(F.col("age") >= 30)
# batch3_df= batch1_df.union(batch2_df)
# print(customer_df.count())
# print(batch3_df.count())

# here if we wanted to remove duplicated we batch3_df = batch1_df.union(batch2_Ddf).distinct()



# event_df = spark.read.option("multiLine", True).json(str(event_filepath))
# # joined_events = event_df.join(
# #     customer_df,
# #     on="customer_id",
# #     how="left"
# # )
# df1 = event_df.filter(F.col("event_type") == "purchase")

# df2 = df1.groupBy("customer_id").count()

# df3 = df2.orderBy(F.col("count").desc())

# df3.explain("formatted")












# # Invalid events: customer does not exist
# invalid_events = joined_events.filter(
#     F.col("first_name").isNull()
# )

# # Valid events: customer exists
# valid_events = joined_events.filter(
#     F.col("first_name").isNotNull()
# )
# total_events = valid_events.count()
# total_purchases = valid_events.filter(
#     F.col("event_type") == "purchase"
# ).count()
# product_analysis = valid_events.groupBy("product_id").agg(
#       F.sum(
#           F.when(F.col("event_type") == "product_view", 1).otherwise(0)
#       ).alias("total_views"),
#       F.sum(
#           F.when(F.col("event_type") == "purchase", 1).otherwise(0)
#       ).alias("total_purchases")
# )
# product_analysis.orderBy(F.col("total_views").desc()).show(10)
# product_analysis = product_analysis.withColumn(
#         "product_conversion_rate",
#         F.when(F.col("total_views") >0, (F.col("total_purchases") / F.col("total_views")) * 100).otherwise(0)
# )













# customer_count = valid_events.select("customer_id").distinct().count()
# distinct_type = valid_events.filter(
#     F.col("event_type") == "purchase").select("customer_id").distinct().count()
# percentage = (distinct_type /customer_count ) * 100 
# print(f"Percentage of customers who made purchases: {percentage:.2f}%")
# print("Total events:", event_df.count())
# print("Valid events:", valid_events.count())
# print("Invalid events:", invalid_events.count())






# event_df.filter(F.col("event_type") == "purchase").groupBy("customer_id" )\
#      .count()\
#      .withColumnRenamed("count", "event_count")\
#     .orderBy(F.col("event_count").desc())\
#     .limit(10)\
#     .show()






# event_df = (event_df
#             .withColumn("page", F.col("event_data.page"))
#             .withColumn("product_id", F.col("event_data.product_id")))
# event_df.show(5, truncate=False)

# now if we want to delete the data then we can do event_df.
# now i want to convert event_timesatmp to a timestamp rather than a string
# event_df = event_df.withColumn("event_timestamp", F.to_timestamp(F.col("event_timestamp")))
# # event_df.printSchema()
# event_df.filter(F.col("event_timestamp").isNull()).show()





















# # # valid_payments = payment_df.filter(F.col("amount") > 0)
# invalid_payments = payment_df.filter(F.col("amount") <=0)
# invalid_payments = invalid_payments.withColumn(
#     "rejection_reason",
#     F.lit("invalid_payment_amount")
# )
# # invalid_payments.select(
# #     "payment_id",
# #     "amount",
# #     "rejection_reason"
# # ).show(truncate=False)
# path = QUARANTINE_DIR / "invalid_payments.json"
# invalid_payments.write.mode("overwrite").json(str(path))

# print(path.exists())
# print(list(path.iterdir()) if path.exists() else "Directory not created")










# raja = payment_df.filter(F.col("amount")<=0)
# raja.show()
# print(raja.count())
# #  here filter and count return smth whereas show doesn't really return anything
# payment_df = (payment_df
#               .withColumn("currency", F.col("transaction_details.currency"))
#               .withColumn("transaction_id", F.col("transaction_details.transaction_id")))
# payment_df.select(
#     "payment_id",
#     "order_id",
#     "currency",
#     "transaction_id"
# ).show(truncate=False)
#truncate here means spark can display the full name else it wil return the shorthand version which is pretty shti


# payment_df.show(5,truncate= False)
# payment_df.printSchema()
# payment_df.count()
#till now we are working with csv now we need to learn to work with json as well
# here = order_df.withColumn(
#     "days_since_order",
#     F.datediff(F.current_date(), "order_date")
# )
# here = order_df.withColumn(
#     "order_month_year", F.date_format("order_date", "MMM-yyyy")
# )
# joined = order_df.join(customer_df, on = "customer_id" , how = "inner")
# joined = joined.withColumn(
#     "days_since_registration",
#     F.datediff("order_date","created_at")
# )

# here = (order_df.withColumn("order_year",F.year("order_date"))
#                .withColumn("order_month", F.month("order_date"))
#                .withColumn("order_day", F.to_date("order_date")
# cleaned_df = customer_df.withColumn("cleaned_email", F.trim("email"))
# standardard_email = customer_df.withColumn("standard_email",F.lower("email"))
# combined_df = customer_df.withColumn("ultimate_email", F.lower(F.trim("email")))
# window_spec= Window.partitionBy("customer_id").orderBy("order_date")
# window_spec = Window.partitionBy("customer_id").orderBy("order_date")
# window_spec= (Window.partitionBy("customer_id").orderBy("order_date").rowsBetween(-2,0))
# ranked_df = order_df.withColumn("moving_avg", F.avg("total_amount").over(window_spec))

# customer_df.filter(F.col("email").isNull()).count()
# clean_customer_df = customer_df.dropna(subset=["email"]) # how = "all this will drop rows where all the values are missing
# #thres = 4 keeps rows that has at least 4 non null valus but i dont know if we will ever really use thsi
# filled_customer_df=customer_df.fillna({"email" : "unknown@example.com"})

# running_total_df  = order_df.withColumn("running_total", F.sum("total_amount").over(window_spec))
# ranked_df =( 
#          order_df
#          .withColumn("previous_order_amount", F.lag("total_amount").over(window_spec))
#          .withColumn("spending_difference", F.col("total_amount") - F.col("previous_order_amount"))
#          .withColumn("next_order_amount", F.lead("total_amount").over(window_spec))
# )
# ranked_df = (
#     order_df
#     .withColumn("row_number", F.row_number().over(window_spec))
#     .withColumn("rank", F.rank().over(window_spec))
#     .withColumn("dense_rank", F.dense_rank().over(window_spec))
# )
# ranked_df.filter(F.col("row_number") > F.col("dense_rank")).select("customer_id","order_id","total_amount","row_number","rank","dense_rank").show(10)
# rank_order_df = order_df.withColumn("order_rank", F.row_number().over(window_spec))

spark.stop()