"""
Central configuration for the
Real-Time Clickstream Analytics &
Financial Reconciliation Lakehouse project.
"""

from pathlib import Path

# ============================================================
# PROJECT
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

CONFIGS_DIR = PROJECT_ROOT / "configs"

DATA_SOURCES_DIR = PROJECT_ROOT / "data_sources"

ARTIFACTS_DIR = PROJECT_ROOT / "artifacts"

LAKEHOUSE_DIR = PROJECT_ROOT / "lakehouse"

# ============================================================
# ENVIRONMENT
# ============================================================

ENVIRONMENT = "development"

# ============================================================
# AWS
# ============================================================

AWS_REGION = "us-east-1"

S3_BUCKET = "real-time-clickstream-financial-reconciliation-data-lake"

# Hadoop S3A Credentials Provider
#
# Resolution Order:
# 1. Environment Variables
# 2. ~/.aws/credentials
# 3. EC2 IAM Role
# 4. ECS Task Role
#
S3A_CREDENTIALS_PROVIDER = (
    "com.amazonaws.auth.DefaultAWSCredentialsProviderChain"
)

# ============================================================
# SPARK
# ============================================================

SPARK_APP_NAME = (
    "Real-Time Clickstream Analytics & Financial Reconciliation"
)

SPARK_MASTER = "local[*]"

# ============================================================
# ICEBERG
# ============================================================

ICEBERG_CATALOG = "lakehouse"

ICEBERG_NAMESPACE = "default"

# ============================================================
# KAFKA
# ============================================================

# Kafka bootstrap servers shared by:
# - Kafka Producers
# - Spark Structured Streaming
# - Future Kafka Consumers

KAFKA_BOOTSTRAP_SERVERS = (
    "localhost:9092,"
    "localhost:9093,"
    "localhost:9094"
)

KAFKA_PRODUCER_BOOTSTRAP_SERVERS = (
    KAFKA_BOOTSTRAP_SERVERS.split(",")
)

CLICKSTREAM_TOPIC = "ecom-clickstream-events"

SERVER_LOG_TOPIC = "backend-server-logs"

BACKEND_LOGS_TOPIC = SERVER_LOG_TOPIC

# ============================================================
# SPARK STREAMING
# ============================================================

STARTING_OFFSETS = "latest"

FAIL_ON_DATA_LOSS = "false"

CLICKSTREAM_SOURCE_SYSTEM = "clickstream"

BACKEND_LOGS_SOURCE_SYSTEM = "backend_server_logs"

# ============================================================
# DATA SOURCE DIRECTORIES
# ============================================================

CLICKSTREAM_DIR = (
    DATA_SOURCES_DIR / "clickstream_generator"
)

POSTGRES_DIR = (
    DATA_SOURCES_DIR / "postgres_setup"
)

LOG_GENERATOR_DIR = (
    DATA_SOURCES_DIR / "log_generator"
)

LOGISTICS_DIR = (
    DATA_SOURCES_DIR / "logistics_simulator"
)

# ============================================================
# DATASETS
# ============================================================

CLICKSTREAM_DATASET_DIR = (
    CLICKSTREAM_DIR / "datasets"
)

POSTGRES_DATASET_DIR = (
    POSTGRES_DIR / "datasets"
)

LOGISTICS_DATASET_DIR = (
    LOGISTICS_DIR / "datasets"
)

# ============================================================
# ARTIFACTS
# ============================================================

CHECKPOINT_DIR = (
    ARTIFACTS_DIR / "checkpoints"
)

LOGS_DIR = (
    ARTIFACTS_DIR / "logs"
)

TEMP_DIR = (
    ARTIFACTS_DIR / "temp"
)

# ============================================================
# ICEBERG NAMESPACES
# ============================================================

BRONZE_DATABASE = "bronze"

SILVER_DATABASE = "silver"

GOLD_DATABASE = "gold"

# ============================================================
# ICEBERG WAREHOUSE
# ============================================================

# Root Iceberg warehouse registered with AWS Glue Catalog.
# Layer database locations are stored on the AWS Glue database
# LocationUri so Iceberg creates tables under warehouse/<layer>.

WAREHOUSE_PATH = (
    f"s3://{S3_BUCKET}/warehouse"
)

# ============================================================
# EXPLICIT TABLE ROOTS
# ============================================================

BRONZE_TABLE_ROOT = (
    f"{WAREHOUSE_PATH}/bronze"
)

SILVER_TABLE_ROOT = (
    f"{WAREHOUSE_PATH}/silver"
)

GOLD_TABLE_ROOT = (
    f"{WAREHOUSE_PATH}/gold"
)

ICEBERG_NAMESPACE_LOCATIONS = {
    BRONZE_DATABASE: BRONZE_TABLE_ROOT,
    SILVER_DATABASE: SILVER_TABLE_ROOT,
    GOLD_DATABASE: GOLD_TABLE_ROOT,
}

# ============================================================
# STREAMING CHECKPOINTS
# ============================================================

BRONZE_CHECKPOINT_PATH = (
    f"s3a://{S3_BUCKET}/checkpoints/bronze"
)

BACKEND_LOGS_CHECKPOINT_PATH = (
    f"s3a://{S3_BUCKET}/checkpoints/backend_server_logs"
)

SILVER_CHECKPOINT_PATH = (
    f"s3a://{S3_BUCKET}/checkpoints/silver"
)

GOLD_CHECKPOINT_PATH = (
    f"s3a://{S3_BUCKET}/checkpoints/gold"
)

# ============================================================
# TEST PATHS
# ============================================================

S3_TEST_PATH = (
    f"s3a://{S3_BUCKET}/spark-test"
)

# ============================================================
# ICEBERG WRITE DEFAULTS
# ============================================================

DEFAULT_FILE_FORMAT = "parquet"

DEFAULT_COMPRESSION = "zstd"

# ============================================================
# DEPENDENCY VERSIONS
# ============================================================

SPARK_VERSION = "3.5.0"

SCALA_VERSION = "2.12"

ICEBERG_VERSION = "1.10.1"

ICEBERG_AWS_BUNDLE_VERSION = ICEBERG_VERSION

HADOOP_AWS_VERSION = "3.3.4"

SPARK_SQL_KAFKA_VERSION = SPARK_VERSION
