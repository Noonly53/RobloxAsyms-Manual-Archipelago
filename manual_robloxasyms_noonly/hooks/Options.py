# Object classes from AP that represent different types of options that you can create
from Options import Option, FreeText, NumericOption, Toggle, DefaultOnToggle, Choice, TextChoice, Range, NamedRange, OptionGroup, PerGameCommonOptions, OptionSet
# These helper methods allow you to determine if an option has been set, or what its value is, for any player in the multiworld
from ..Helpers import is_option_enabled, get_option_value
from typing import Type, Any


####################################################################
# NOTE: At the time that options are created, Manual has no concept of the multiworld or its own world.
#       Options are defined before the world is even created.
#
# Example of creating your own option:
#
#   class MakeThePlayerOP(Toggle):
#       """Should the player be overpowered? Probably not, but you can choose for this to do... something!"""
#       display_name = "Make me OP"
#
#   options["make_op"] = MakeThePlayerOP
#
#
# Then, to see if the option is set, you can call is_option_enabled or get_option_value.
#####################################################################


# To add an option, use the before_options_defined hook below and something like this:
#   options["total_characters_to_win_with"] = TotalCharactersToWinWith
#

class RemovedCharacters(OptionSet):
    """Which characters you would like to exlude from the Multiworld, it is recommended to remove a few killers.
    Format:
    [Game Name] - [Character Name]"""
    display_name = "Characters to Exclude"
    default = frozenset([])
    valid_keys = frozenset([
        "Forsaken - Noob",
        "Forsaken - 007n7",
        "Forsaken - Veeronica",
        "Forsaken - Shedletsky",
        "Forsaken - Two Time",
        "Forsaken - Guest 1337",
        "Forsaken - Chance",
        "Forsaken - Jane Doe",
        "Forsaken - Elliot",
        "Forsaken - Builderman",
        "Forsaken - Dusekkar",
        "Forsaken - Taph",
        "Forsaken - Helperbot",
        "Forsaken - Slasher",
        "Forsaken - c00lkidd",
        "Forsaken - John Doe",
        "Forsaken - 1x1x1x1",
        "Forsaken - Noli",
        "Forsaken - Nosferatu",
        "Forsaken - Guest 666",
        "Forsaken - Azure",
        "Forsaken - Stalker",
        "DoD - Adrenaline",
        "DoD - Banana Peel",
        "DoD - Block",
        "DoD - Bonuspad",
        "DoD - Bugle",
        "DoD - Caretaker",
        "DoD - Cloak",
        "DoD - Dash",
        "DoD - Flashlight",
        "DoD - Hotdog",
        "DoD - Punch",
        "DoD - Pie",
        "DoD - Reroll",
        "DoD - Revolver",
        "DoD - Taunt",
        "DoD - Pursuer",
        "DoD - Badware",
        "DoD - Artful",
        "DoD - Harken",
        "DoD - Killdroid",
        "OM - Sonic",
        "OM - Tails",
        "OM - Knuckles",
        "OM - Amy",
        "OM - Cream",
        "OM - Metal Sonic",
        "OM - Eggman",
        "OM - Silver",
        "OM - Blaze",
        "OM - 2011X",
        "OM - Kolossos",
        "OM - Tripwire",
        "OM - Fleetway",
        "PS - Dante",
        "PS - Mikaela",
        "PS - Nyan",
        "PS - Fukatsuki",
        "PS - Crafter",
        "PS - Vinnie",
        "PS - Tac9",
        "PS - Roflpix",
        "PS - The Kit",
        "PS - PartyPwny",
        "PS - DotX",
        "PS - Blankstare",
        "PS - Sweep",
        "PS - Captain Limewire",
        "PS - Jack Noir",
        "JOMA - Noob",
        "JOMA - Jester",
        "JOMA - Brawler",
        "JOMA - Firefighter",
        "JOMA - Guest",
        "JOMA - Sheriff",
        "JOMA - Shielder",
        "JOMA - Wrecker",
        "JOMA - Maniac",
        "JOMA - Sniper",
        "JOMA - Assistant",
        "JOMA - Doctor",
        "JOMA - Hemomancer",
        "JOMA - Vocalist",
        "JOMA - Poltergeist",
        "JOMA - Spotter",
        "JOMA - Dullahan",
        "JOMA - Anarchist",
        "JOMA - Executioner",
        "JOMA - Firework",
        "JOMA - Chronos",
        "JOMA - Hunter",
        "JOMA - Custodian",
        "JOMA - Chaser",
        "JOMA - Sin",
        "JOMA - Apprentice",
        "JOMA - Flarereaver",
        "99STS - Dart",
        "99STS - Gulp",
        "99STS - Quack",
        "99STS - Slam",
        "99STS - Rocket",
        "99STS - Destruct",
        "99STS - Remedy",
        "99STS - Tracker",
        "99STS - Shine",
        "99STS - Murmur",
        "99STS - Arachnid",
        "99STS - Vernon",
        "99STS - Emory",
        "99STS - Bloom Eye"
    ])

# This is called before any manual options are defined, in case you want to define your own with a clean slate or let Manual define over them
def before_options_defined(options: dict[str, Type[Option[Any]]]) -> dict[str, Type[Option[Any]]]:
    options["removed_characters"] = RemovedCharacters
    return options

# This is called after any manual options are defined, in case you want to see what options are defined or want to modify the defined options
def after_options_defined(options: Type[PerGameCommonOptions]):
    # To access a modifiable version of options check the dict in options.type_hints
    # For example if you want to change DLC_enabled's display name you would do:
    # options.type_hints["DLC_enabled"].display_name = "New Display Name"

    #  Here's an example on how to add your aliases to the generated goal
    # options.type_hints['goal'].aliases.update({"example": 0, "second_alias": 1})
    # options.type_hints['goal'].options.update({"example": 0, "second_alias": 1})  #for an alias to be valid it must also be in options

    pass

# Use this Hook if you want to add your Option to an Option group (existing or not)
def before_option_groups_created(groups: dict[str, list[Type[Option[Any]]]]) -> dict[str, list[Type[Option[Any]]]]:
    # Uses the format groups['GroupName'] = [TotalCharactersToWinWith]
    groups.setdefault('Global Options', []).append(RemovedCharacters)

    from ..Options import manual_options
    goal_option = manual_options.get('goal')
    goal_options_group = groups.setdefault('Goal Options', [])
    if goal_option not in goal_options_group:
            goal_options_group.insert(0, goal_option)
    return groups

def after_option_groups_created(groups: list[OptionGroup]) -> list[OptionGroup]:
    return groups
