from pathlib import Path
from pyspark.sql import SparkSession

def run(spark: SparkSession, raw_path: Path):
    orders = spark.read.option("header", True).csv(raw_path / "orders.csv")
    products = spark.read.option("header", True).csv(raw_path / "products.csv")
    customers = spark.read.option("header", True).csv(raw_path / "customers.csv")
    returns = spark.read.option("header", True).csv(raw_path / "returns.csv")
    return orders, products, customers, returns