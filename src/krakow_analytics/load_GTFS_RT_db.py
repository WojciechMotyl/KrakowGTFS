"""Load data from a SQLite database used for GTFS real-time data."""

import os
from pathlib import Path

import polars as pl


def load_db_to_df(
    db_path: str | os.PathLike[str],
    table_name: str,
) -> pl.DataFrame:
    """Load all rows from a SQLite table into a Polars data frame.

    Args:
        db_path: Path to the SQLite database file.
        table_name: Name of the table to read.

    Returns:
        The contents of the requested table as a Polars data frame.
    """
    db_path = Path(db_path)
    uri = f"sqlite:///{db_path.as_posix()}"
    query = f"SELECT * FROM {table_name}"

    return pl.read_database_uri(query=query, uri=uri)