"""
AWS Glue Catalog helpers for Iceberg namespace configuration.
"""

from __future__ import annotations

from typing import Any


GLUE_DATABASE_INPUT_FIELDS = (
    "Description",
    "Parameters",
    "CreateTableDefaultPermissions",
    "TargetDatabase",
    "FederatedDatabase",
)


def build_database_input(
    database: dict[str, Any],
    location_uri: str,
) -> dict[str, Any]:
    """
    Build a Glue DatabaseInput while preserving existing database metadata.
    """

    database_input: dict[str, Any] = {
        "Name": database["Name"],
        "LocationUri": location_uri,
    }

    for field in GLUE_DATABASE_INPUT_FIELDS:
        if field in database:
            database_input[field] = database[field]

    return database_input


def get_database_location_uri(
    glue_client,
    namespace: str,
) -> str | None:
    """
    Read the LocationUri stored on an AWS Glue database.
    """

    database = glue_client.get_database(
        Name=namespace,
    )["Database"]

    return database.get("LocationUri")


def set_database_location_uri(
    glue_client,
    namespace: str,
    location_uri: str,
) -> None:
    """
    Store the Iceberg namespace location on the AWS Glue database.
    """

    database = glue_client.get_database(
        Name=namespace,
    )["Database"]

    glue_client.update_database(
        Name=namespace,
        DatabaseInput=build_database_input(
            database,
            location_uri,
        ),
    )
