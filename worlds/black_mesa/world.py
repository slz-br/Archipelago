from worlds.AutoWorld import World
from worlds.black_mesa import web_world

from . import options as blackmesa_options

class BlackMesaWorld(World):
    """Black Mesa is a fan remake of Valve's first-person shooter Half-Life (1998)."""

    game = "Black Mesa"

    web = web_world.BlackMesaWebWorld()

    options_dataclass = blackmesa_options.BlackMesaOptions
    options: blackmesa_options.BlackMesaOptions