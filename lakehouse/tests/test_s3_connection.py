from configs.spark.spark_session import get_spark_session

spark = get_spark_session("Spark Session Test")

data = [
    ("vinay", 1),
    ("clickstream", 2),
]

df = spark.createDataFrame(
    data,
    ["name", "id"]
)

df.show()

print(f"\nSpark Version: {spark.version}")

spark.stop()