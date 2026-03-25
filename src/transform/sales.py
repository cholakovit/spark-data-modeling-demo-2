from pyspark.sql import DataFrame
from pyspark.sql import functions as F
from pyspark.sql.functions import broadcast

# transform the orders and products data into a fact_sales table
def run(orders: DataFrame, products: DataFrame) -> DataFrame:
    # cast the quantity and amount to int and double respectively
    orders = orders.withColumn("quantity", F.col("quantity").cast("int"))
    # cast the amount to double
    orders = orders.withColumn("amount", F.col("amount").cast("double"))
    # cast the order_date to date
    orders = orders.withColumn("order_date", F.col("order_date").cast("date"))
    # cast the price to double
    products = products.withColumn("price", F.col("price").cast("double"))
    # join the orders and products on product_id
    joined = orders.join(broadcast(products), "product_id", "left")
    # calculate the revenue
    return joined.withColumn("revenue", F.col("quantity") * F.col("price"))