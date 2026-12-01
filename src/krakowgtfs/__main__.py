"""Package entrypoint for scheduled static and dynamic GTFS downloads."""
import logging
from datetime import datetime
import urllib.error

from apscheduler.schedulers.blocking import BlockingScheduler

from .files_for_dynamic_data import (
    check_data_correctness,
    get_data_from_url,
    init_db,
    parse_ztp_pb,
    save_to_db,
)
from .files_for_static_data import all_in_one, get_current_file_id


def download_new_static_data(
    url: str, file_name: str, file_with_data: str
) -> None:

    try:
        logging.info("Downloading new static data...")
        all_in_one(url, file_name, file_with_data)
        logging.info("End of static data download...")
    except Exception as e:
        logging.exception(e)


def get_dynamic_data(
    vehicle_positions_url: str,
    trip_updates_url: str,
    headers: dict[str, str],
    db_name: str = "ztp_krakow.db",
    vehicle_type: str = "A",
) -> None:
    logging.info("Getting new dynamic data...")
    try:
        schedule_id = get_current_file_id()
        vehicle_positions_data = get_data_from_url(
            vehicle_positions_url, headers
        )
        trip_updates_data = get_data_from_url(trip_updates_url, headers)

        if check_data_correctness(vehicle_positions_data):
            bus_rows = parse_ztp_pb(
                vehicle_positions_data,
                schedule_id,
                trip_updates_data,
                vehicle_type=vehicle_type,
            )
            save_to_db(bus_rows, db_name)
            logging.info(
                "Downloaded %d bytes. Saved %d records.",
                len(vehicle_positions_data),
                len(bus_rows),
            )
    except urllib.error.URLError as error:
        logging.warning("Network or timeout problem: %s", error)
    except Exception as error:
        logging.exception("Unexpected dynamic data download error: %s", error)
    finally:
        logging.info("End of dynamic data getting...")

if __name__ == "__main__":

    URL_STATIC_DATA = "https://gtfs.ztp.krakow.pl/GTFS_KRK_A.zip"
    URL_VEHICLE_POSITIONS_BUS = (
        "https://gtfs.ztp.krakow.pl/VehiclePositions_A.pb"
    )
    URL_TRIP_UPDATES_BUS = "https://gtfs.ztp.krakow.pl/TripUpdates_A.pb"
    HEADERS = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "Chrome/120.0.0.0 Safari/537.36"
        )
    }

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        datefmt="%d-%m-%Y %H:%M:%S"
    )

    scheduler = BlockingScheduler()
    static_file_update_interval = 43200  # 12 hours
    dynamic_data_interval = 30  # 30 seconds

    init_db()

    scheduler.add_job(
        download_new_static_data,
        args=[URL_STATIC_DATA, "GTFS_KRK_A.zip", "table.csv"],
        trigger="interval",
        seconds=static_file_update_interval,
        next_run_time=datetime.now(),
        max_instances=1,
        coalesce=True
    )
    scheduler.add_job(
        get_dynamic_data,
        args=[
            URL_VEHICLE_POSITIONS_BUS,
            URL_TRIP_UPDATES_BUS,
            HEADERS,
        ],
        kwargs={"vehicle_type": "A"},
        trigger="interval",
        seconds=dynamic_data_interval,
        next_run_time=datetime.now(),
        max_instances=1,
        coalesce=True,
    )

    logging.info("Program starts working...")
    scheduler.start()

