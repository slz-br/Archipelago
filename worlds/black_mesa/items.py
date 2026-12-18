from typing import Any

from BaseClasses import Item, ItemClassification
from worlds.black_mesa import BlackMesaWorld
from worlds.black_mesa.data import ITEMS

class BlackMesaItem(Item):
    game = "Black Mesa"

def create_items(world: BlackMesaWorld):
    item: dict[str, Any] # giving item a type so the python interpreter doesn't scream at me
    for item in ITEMS:
        BlackMesaItem(
            item["name"],
            name_to_item_classification(item["classification"]),
            item["id"],
            world.player
        )

def name_to_item_classification(name) -> ItemClassification :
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