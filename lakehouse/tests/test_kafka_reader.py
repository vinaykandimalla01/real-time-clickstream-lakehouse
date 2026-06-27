import pytest

from lakehouse.streaming.kafka_reader import (
    create_kafka_stream,
    create_clickstream_stream,
    create_server_log_stream
)


# ==========================================================
# EMPTY TOPIC
# ==========================================================

def test_create_kafka_stream_empty_topic():

    with pytest.raises(ValueError):

        create_kafka_stream("")


# ==========================================================
# CLICKSTREAM STREAM
# ==========================================================

def test_clickstream_stream():

    stream = create_clickstream_stream()

    assert stream.isStreaming


# ==========================================================
# SERVER LOG STREAM
# ==========================================================

def test_server_log_stream():

    stream = create_server_log_stream()

    assert stream.isStreaming