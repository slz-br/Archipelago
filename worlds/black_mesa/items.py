from typing import Any

from BaseClasses import Item, ItemClassification
from .data import ITEMS

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from . import BlackMesaWorld
else:
    BlackMesaWorld = object

class BlackMesaItem(Item):
    game = "Black Mesa"


def get_item_name_to_id() -> dict[str, int]:
    item_name_to_id = {}
    item_id = 1
    for item in ITEMS:
        item_name: str = item["name"]
        item_name_to_id[item_name] = item_id
    return item_name_to_id


def create_items(world: BlackMesaWorld):
    item: dict[str, Any] # giving item a type so the python interpreter doesn't scream at me
    for item in ITEMS:
        BlackMesaItem(
            item["name"],
            name_to_item_classification(item["classification"]),
            item["id"],
            world.player
        )


def name_to_item_classification(name) -> ItemClassification:
    match name:
        case "progression":
            return ItemClassification.progression
        case "useful":
            return ItemClassification.useful
        case "filler":
            return ItemClassification.filler
        case "trap":
            return ItemClassification.trap
        case _:
            raise ValueError(f"{name} is not a valid item classification")


ITEM_NAME_TO_ID = get_item_name_to_id()
