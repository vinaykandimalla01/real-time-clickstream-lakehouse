from configs.spark.spark_session import get_spark_session
from configs.settings import S3_TEST_PATH

spark = get_spark_session("S3 Write Test")

data = [
    ("vinay", 1),
    ("clickstream", 2)
]

df = spark.createDataFrame(
    data,
    ["name", "id"]
)

df.write.mode("overwrite").parquet(
    S3_TEST_PATH
)

print("Successfully written to S3.")

spark.stop()
