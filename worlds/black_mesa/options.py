from dataclasses import dataclass
from Options import Choice, OptionGroup, PerGameCommonOptions, Range, Toggle

################################
#             GAME             #
################################

class Goal(Choice):
    """
    Determines the completion goal
    Reach Xen: Enter the portal in Lambda Complex and get to Xen
    Kill Nihilant: Kill Nihilant in "Nihilant"
    Kill Gonarch: Kill Gonarch in "Gonarch's Lair"
    """

    display_name = "Goal"

    option_xen = 0
    option_gonarch = 1
    option_nihilant = 2

    default = 0

class SkipPrologue(Toggle):
    """
    Makes it so the game starts at "Unforeseen Consequences"
    """

    display_name = "Skip Prologue"

class StartWithCrowbar(Toggle):
    """
    You will get the crowbar at the start of the game
    """

    display_name = "Start With Crowbar"

class ProgressiveShotgun(Toggle):
    """
    Splits the Shotgun into 2 checks. The first one gives you the shotgun,
    but you are not able to use the alt-fire (double shot); the second one makes
    it so you can use the alt-fire.
    """

    display_name = "Progressive Shotgun"

##################################
#           DIFFICULTY           #
##################################



#################################
#             TRAPS             #
#################################

@dataclass
class BlackMesaOptions(PerGameCommonOptions):
    goal: Goal
    skipPrologue: SkipPrologue
    startWithCrowbar: StartWithCrowbar
    progressiveShotgun: ProgressiveShotgun

#################################
#         OPTION GROUPS         #
#################################

option_groups = [
    OptionGroup(
        "Game",
        [Goal, SkipPrologue, StartWithCrowbar, ProgressiveShotgun]
    ),
    OptionGroup(
        "Traps",
        []
    )
]
