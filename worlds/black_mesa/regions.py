from BaseClasses import Region
from worlds.black_mesa import BlackMesaWorld


def create_and_connect_regions(world: BlackMesaWorld) -> None:
    create_all_regions(world)
    connect_regions(world)

def create_all_regions(world: BlackMesaWorld) -> None:
    black_mesa_inbound = Region("Black Mesa Inbound", world.player, world.multiworld)
    anomalous_materials = Region("Anomalous Materials", world.player, world.multiworld)
    unforeseen_consequences = Region("Office Complex", world.player, world.multiworld)
    weve_got_hostiles = Region("We've Got Hostiles", world.player, world.multiworld)
    blast_pit = Region("Blast Pit", world.player, world.multiworld)
    power_up = Region("Power Up", world.player, world.multiworld)
    on_a_rail = Region("On A Rail", world.player, world.multiworld)
    apprehension = Region("Apprehension", world.player, world.multiworld)
    residue_processing = Region("Residue Processing", world.player, world.multiworld)
    questionable_ethics = Region("Questionable Ethics", world.player, world.multiworld)
    surface_tension = Region("Surface Tension", world.player, world.multiworld)
    forget_about_freeman = Region("\"Forget About Freeman!\"", world.player, world.multiworld)
    lambda_core = Region("Lambda Core", world.player, world.multiworld)
    xen = Region("Xen", world.player, world.multiworld)
    gonarchs_lair = Region("Gonarch's Lair", world.player, world.multiworld)
    interloper = Region("Interloper", world.player, world.multiworld)
    nihilant = Region("Nihilant", world.player, world.multiworld)

    regions = [
        unforeseen_consequences, weve_got_hostiles, blast_pit, power_up, on_a_rail, apprehension,
        residue_processing, questionable_ethics, surface_tension, forget_about_freeman, lambda_core,
        xen, gonarchs_lair, interloper, nihilant
    ]

    # Add Black Mesa Inbound and Anomalous Materials as regions if the 'skip prologue' option is not enabled
    if not world.options.skipPrologue:
        regions.append(black_mesa_inbound)
        regions.append(anomalous_materials)

    world.multiworld.regions += regions

def connect_regions(world: BlackMesaWorld) -> None:
    # TODO: implement
