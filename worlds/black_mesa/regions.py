from BaseClasses import Region
from .data import CHAPTERS

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from . import BlackMesaWorld
else:
    BlackMesaWorld = object

def create_and_connect_regions(world: BlackMesaWorld) -> None:
    create_all_regions(world)
    # connect_regions(world)

def create_all_regions(world: BlackMesaWorld) -> None:
    regions: list[Region] = []
    goal = world.options.goal
    goal_chapter: str
    match goal:
        case "xen":
            goal_chapter = "Xen"
        case "gonarch":
            goal_chapter = "Gonarch's Lair"
        case "nihilant":
            goal_chapter = "Nihilant"
        case _:
            raise ValueError(f"{goal} is not a valid goal option")

    for chapter in CHAPTERS:
        if world.options.skipPrologue and chapter in ("Black Mesa Inbound", "Anomalous Materials"):
            continue
        regions.append(Region(chapter["name"], world.player, world.multiworld))
        if chapter == goal_chapter:
            break

    world.multiworld.regions += regions
