from collections.abc import Mapping
from typing import Any

from worlds.AutoWorld import World

from . import items, locations, regions, rules, web_world
from . import options as blackmesa_options

class BlackMesaWorld(World):
    """Black Mesa is a fan remake of Valve's first-person shooter Half-Life (1998)."""

    game = "Black Mesa"

    web = web_world.BlackMesaWebWorld()

    options_dataclass = blackmesa_options.BlackMesaOptions
    options: blackmesa_options.BlackMesaOptions

    location_name_to_id = locations.LOCATION_NAME_TO_ID
    item_name_to_id = items.ITEM_NAME_TO_ID

    origin_region_name = "Unforeseen Consequences"

    def create_regions(self) -> None:
        regions.create_and_connect_regions(self)
        locations.create_all_locations(self)

    def set_rules(self) -> None:
        rules.set_all_rules(self)

    def create_items(self) -> None:
        items.create_items(self)

    def fill_slot_data(self) -> Mapping[str, Any]:
        return self.options.as_dict()