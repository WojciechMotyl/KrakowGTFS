"""Load GTFS static metadata and data files from local ZIP archives."""

import logging
import zipfile

import polars as pl

from krakow_analytics.parse_zip_files import (
    parse_data_from_txt_file,
    read_file_from_zip,
)


def load_metadata_table(file_path: str) -> pl.DataFrame:
    """Load a metadata CSV file into a Polars data frame.

    Args:
        file_path: Path to the metadata CSV file.

    Returns:
        The loaded Polars data frame.
    """
    return pl.read_csv(file_path)


def compose_zipfile_name(
    file_id: int,
    date_of_downlad: str,
    type_of_vehicle: str = "A",
) -> str:
    """Compose a GTFS ZIP archive name for a vehicle type.

    Args:
        file_id: Identifier of the GTFS archive.
        date_of_downlad: Download date included in the archive name.
        type_of_vehicle: Vehicle type code. Supported values are ``A``, ``T``,
            and ``M``.

    Returns:
        The composed ZIP archive name.

    Raises:
        ValueError: If the vehicle type is not supported.
    """
    vehicle_types = {
        "A": "Buses",
        "T": "Trams",
        "M": "Metropolian",
    }

    if type_of_vehicle not in vehicle_types:
        raise ValueError("Given type_of_vehicle is wrong")

    return (
        f"GTFS_KRK_{type_of_vehicle}_{date_of_downlad}_id_{file_id}.zip"
    )


def get_row_data_from_metadata_df(
    metadata_df: pl.DataFrame,
    row_index: int,
) -> tuple[int, str]:
    """Get the GTFS archive identifier and download date from a metadata row.

    Args:
        metadata_df: Data frame containing GTFS metadata.
        row_index: Zero-based index of the metadata row.

    Returns:
        The archive identifier and download date.

    Raises:
        ValueError: If the requested row index is outside the data frame.
    """
    if row_index >= len(metadata_df):
        raise ValueError(f"There is no index number {row_index} in metadata_df")

    return metadata_df.select(
        pl.col("id"),
        pl.col("date_of_download"),
    ).row(row_index)


def load_files_from_gtfs_zip_to_df(
    file_path: str,
    *args: str,
) -> dict[str, pl.DataFrame | None]:
    """Load selected files from a GTFS static ZIP archive.

    Args:
        file_path: Path to the GTFS ZIP archive.
        *args: Names of files to load from the archive.

    Returns:
        A mapping of requested file names to loaded data frames. Missing or
        failed files map to ``None``.

    Raises:
        FileNotFoundError: If the path is not a ZIP file or is damaged.
    """
    files_to_load = list(args)
    loaded_df: dict[str, pl.DataFrame | None] = {}

    if zipfile.is_zipfile(file_path):
        with zipfile.ZipFile(file_path, "r") as zf:
            files_in_archive = zf.namelist()
            for file in files_to_load:
                if file in files_in_archive:
                    try:
                        loaded_df[file] = read_file_from_zip(
                            zf,
                            file,
                            parse_data_from_txt_file,
                        )
                    except Exception:
                        logging.exception(
                            f"Failed to load {file} from archive {file_path}"
                        )
                        loaded_df[file] = None

                else:
                    logging.warning(
                        f"Given file {file} is not in archieve and "
                        "will not be load"
                    )
    else:
        raise FileNotFoundError(
            f"There is no zipfile or file is damaged in path {file_path}"
        )

    return loaded_df
