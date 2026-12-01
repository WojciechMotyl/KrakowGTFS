"""Static GTFS download and parsing functionality."""

from .get_static_file import (
    all_in_one,
    check_file_update,
    create_file_name,
    create_new_csvfile,
    create_path,
    get_date,
    get_file,
    get_file_id,
    get_last_etag,
    get_new_etag,
    write_new_entry,
    get_current_file_id,
)
from .load_static_data import (
    read_file_from_zip,
    read_stops_file,
    read_trips_file,
    read_routes_file,
    creating_dict_of_stops_objects,
    creating_dict_of_trips_objects,
    creating_dict_of_routes_objects,
)
from .stops import Stop
from .trips import Trip
from .routes import Route

__all__ = [
    "all_in_one",
    "check_file_update",
    "create_file_name",
    "create_new_csvfile",
    "create_path",
    "get_date",
    "get_file",
    "get_file_id",
    "get_current_file_id",
    "get_last_etag",
    "get_new_etag",
    "read_file_from_zip",
    "read_stops_file",
    "read_trips_file",
    "read_routes_file",
    "creating_dict_of_stops_objects",
    "creating_dict_of_trips_objects",
    "creating_dict_of_routes_objects",
    "write_new_entry",
    "Stop",
    "Trip",
    "Route",
]
