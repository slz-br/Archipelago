from BaseClasses import Region
from worlds.black_mesa import BlackMesaWorld
from worlds.black_mesa.data import CAMPAIGN

def create_and_connect_regions(world: BlackMesaWorld) -> None:
    create_all_regions(world)
    connect_regions(world)

def create_all_regions(world: BlackMesaWorld) -> None:
    regions: list[Region] = []
    for chapter in CAMPAIGN["chapters"]:
        if world.options.skipPrologue and chapter in ("Black Mesa Inbound", "Anomalous Materials"):
            continue
        regions.append(Region(chapter, world.player, world.multiworld))

    world.multiworld.regions += regions

def connect_regions(world: BlackMesaWorld) -> None:
    # TODO: implement
