from pyspark.sql import DataFrame

# check the quality of the data
def run(df: DataFrame, key_cols: list[str], name: str) -> DataFrame:
    # count the number of rows before dropping the null values
    before = df.count()
    # drop the rows with null values in the key_cols
    for col in key_cols:
        df = df.dropna(subset=[col])
    # count the number of rows after dropping the null values
    after = df.count()
    # if the number of rows before and after dropping the null values is different, print the number of rows dropped
    if before > after:
        print(f"{name}: dropped {before - after} rows with null values in {key_cols}")
    return df