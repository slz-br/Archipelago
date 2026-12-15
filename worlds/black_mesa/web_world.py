from BaseClasses import Tutorial
from worlds.AutoWorld import WebWorld

class BlackMesaWebWorld(WebWorld):
    game = "Black Mesa"
    theme = "grassFlowers"

    setup_en = Tutorial(
        "Multiworld Setup Guide",
        "A guide for setting up Black Mesa for MultiWorld",
        "English",
        "setup_en.md",
        "setup/en",
        ["Slz"],
    )

    tutorials = [setup_en]
    game_info_languages = ["English"]