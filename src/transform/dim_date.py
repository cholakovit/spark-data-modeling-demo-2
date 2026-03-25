from pyspark.sql import SparkSession, DataFrame
from pyspark.sql import functions as F

def run(spark: SparkSession, min_date: str, max_date: str) -> DataFrame:
    from datetime import datetime, timedelta
    # convert the min_date to a string in the format of YYYY-MM-DD
    start = datetime.strftime(min_date, "%Y-%m-%d")
    # convert the max_date to a string in the format of YYYY-MM-DD
    end = datetime.strftime(max_date, "%Y-%m-%d")
    # create a list of dates from the start date to the end date
    dates = [(start + timedelta(days=i)).strftime("%Y-%m-%d") for i in range((end - start).days + 1)]
    # create a dataframe with the dates
    df = spark.createDateFrame([(d,) for d in dates], ["order_date"])
    # return the dataframe with the date_id, year, month, and week columns
    return df.withColumn("date_id", F.col("order_date")) \
        .withColumn("year", F.year(F.col("order_date"))) \
        .withColumn("month", F.month(F.col("order_date"))) \
        .withColumn("week", F.weekofyear(F.col("order_date")))