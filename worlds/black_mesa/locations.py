from typing import Any

from BaseClasses import Location
from worlds.black_mesa import BlackMesaWorld
from worlds.black_mesa.data import CHAPTERS


class BlackMesaLocation(Location):
    name = "Black Mesa"


def create_all_locations(world: BlackMesaWorld) -> None:
    create_locations(world)


def create_locations(world: BlackMesaWorld) -> None:
    match world.options.goal:
        case "Xen":
            goal_location = "bm_c3a2i"
        case "Gonarch":
            goal_location = "bm_c4a2c"
        case "Nihilant":
            goal_location = "bm_c4a4a"
        case _:
            raise ValueError(f"{world.options.goal} is not a valid goal")

    should_continue = True
    chapter: dict[str, Any]
    for chapter in CHAPTERS:
        # If world.options.skipPrologue is enabled, don't include the locations in the first 2 chapters
        if world.options.skipPrologue and chapter in ("Black Mesa Inbound", "Anomalous Materials"):
            continue

        region = world.get_region(chapter["name"])

        for bm_map in chapter["maps"]:  # Get all the maps from the chapter and register them as locations
            region.add_locations(bm_map)
            if bm_map == goal_location:  # If the current map is the goal, stop adding new locations
                should_continue = False
                break

        if not should_continue:
            break
