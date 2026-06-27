"""
Clickstream Kafka Consumer

Reads clickstream events from Kafka using Spark Structured Streaming.
"""

from configs.spark.spark_session import get_spark_session
from configs.settings import CLICKSTREAM_TOPIC

from lakehouse.streaming.kafka_reader import read_kafka_stream


def main():

    spark = get_spark_session(
        "Clickstream Consumer"
    )

    raw_df = read_kafka_stream(
        spark=spark,
        topic=CLICKSTREAM_TOPIC,
    )

    query = (
        raw_df.writeStream
        .format("console")
        .outputMode("append")
        .option("truncate", False)
        .start()
    )

    query.awaitTermination()


if __name__ == "__main__":
    main()