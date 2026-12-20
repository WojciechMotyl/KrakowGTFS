"""Helpers for reading and parsing GTFS files from ZIP archives."""

import zipfile as zf
from typing import BinaryIO, Callable

import polars as pl


def read_file_from_zip(
        zip_file: zf.ZipFile,
        file_name: str,
        parser_func: Callable[[BinaryIO], pl.DataFrame],
) -> pl.DataFrame:
    """Read a file from a ZIP archive and pass it to a parser.

    Args:
        zip_file: Open ZIP archive containing the file to read.
        file_name: Name of the file inside the ZIP archive.
        parser_func: Callable that parses the opened binary file.

    Returns:
        The parsed Polars data frame.

    Raises:
        KeyError: If the file is missing from the ZIP archive.
        Any exception raised while parsing the file.
    """
    with zip_file.open(file_name) as file:
        return parser_func(file)


def parse_data_from_txt_file(file: BinaryIO) -> pl.DataFrame:
    """Parse a comma-separated text file into a Polars data frame.

    Args:
        file: Binary stream containing comma-separated text data.

    Returns:
        The parsed Polars data frame.

    Raises:
        No exceptions are raised for parsing errors.
    """
    return pl.read_csv(file, separator=",")
