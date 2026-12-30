from .data import CHAPTERS
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from . import BlackMesaWorld
else:
    BlackMesaWorld = object

def set_all_rules(world: BlackMesaWorld):
    for chapter in CHAPTERS:
        entrance = world.get_entrance(chapter["name"])
        for requirement in chapter["gates"]:
            world.set_rule(entrance, requirement)