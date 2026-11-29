from dataclasses import dataclass
import logging
from typing import Optional

@dataclass
class Route:
    route_id: str
    route_short_name: str
    route_long_name: str
    route_type: str

    def print_info(self):
        logging.info("Route ID: %s", self.route_id)
        logging.info("Route Short Name: %s", self.route_short_name)
        logging.info("Route Long Name: %s", self.route_long_name)
        logging.info("Route Type: %s", self.route_type)
