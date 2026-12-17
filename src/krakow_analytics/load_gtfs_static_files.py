from polars import row_index

from krakow_analytics.parse_zip_files import read_file_from_zip, parse_data_from_txt_file
import polars as pl
import zipfile
import logging

def load_metadata_table(file_path: str) -> pl.DataFrame:
    return pl.read_csv(file_path)

# It creates name of zip archive, which from data wiil be loaded.
def compose_zipfile_name(file_id : int, date_of_downlad: str, type_of_vehicle : str = "A") -> str:

    vehicle_types = {
        "A" : "Busse",
        "T" : "Trams",
        "M" : "Metropolian"
    }

    if type_of_vehicle not in vehicle_types:
        raise ValueError("Given type_of_vehicle is wrong")

    return f"GTFS_KRK_{type_of_vehicle}_{date_of_downlad}_id_{file_id}.zip"

def get_row_data_from_metadata_df(metadata_df : pl.DataFrame, row_index : int) -> tuple[int, str]:
    if row_index >= len(metadata_df):
        raise ValueError(f"There is no index number {row_index} in metadata_df")

    return metadata_df.select(pl.col("id"), pl.col("date_of_download")).row(row_index)


def load_files_from_gtfs_zip_to_df(
        file_path : str,
        *args : str
)-> dict[str, pl.DataFrame | None]:
    files_to_load = list(args)

    loaded_df = {}

    if zipfile.is_zipfile(file_path):
        with zipfile.ZipFile(file_path, "r") as zf:
            files_in_archive = zf.namelist()
            for file in files_to_load:
                if file in files_in_archive:
                    try:
                        loaded_df[file] =  read_file_from_zip(zf, file, parse_data_from_txt_file)
                    except Exception:
                        logging.exception(f"Failed to load {file} from archive {file_path}")
                        loaded_df[file] = None

                else:
                    logging.warning(f"Given file {file} is not in archieve and will not be load")
    else:
        raise FileNotFoundError(f"There is no zipfile or file is damaged in path {file_path}")

    return loaded_df

