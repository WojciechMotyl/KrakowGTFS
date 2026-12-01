from dataclasses import dataclass
import logging
from typing import Optional

@dataclass
class Trip:
    trip_id: str
    route_id: str
    trip_headsign: str
    direction_id: Optional[int]

    def __post_init__(self):
        # changing direction_id to int, if we get str

        try:
            if self.direction_id is not None:
                self.direction_id = int(self.direction_id)
        except ValueError:
            self.direction_id = None

    def print_info(self):
        logging.info("Trip ID: %s", self.trip_id)
        logging.info("Route ID: %s", self.route_id)
        logging.info("Trip Headsign: %s", self.trip_headsign)
        logging.info("Direction ID: %s", self.direction_id)
