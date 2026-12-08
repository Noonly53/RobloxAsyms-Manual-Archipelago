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
class TasksPerCharacter(NamedRange):
    """Amount of tasks / locations for each character when generated.
    Random Each = Random amount for each character
    Only Supports - Forsaken, Outcome Memories, JOMA and Pursuitcore """
    display_name = "Tasks Per Character"
    range_start = 3
    range_end = 10
    default = 5
    special_range_names = {"random each": 11}

class MoveSanity(Choice):
    """Which Move Sanity option you would like to use.
    Currently supports - Forsaken, Outcome Memories, JOMA
    Off - Survivor moves will not be included in generation
    On - Survivors will be replaced with their individual moves and logic will go by what moves you have
    Both - Both Survivors and their moves will be included in generation as seperate necessary items"""
    display_name = "Move Sanity"
    default = 1
    option_Off = 1
    option_On = 2
    option_Both = 3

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
        "Forsaken - Azure"
    ])

class PlayingForsaken(Toggle):
    """Includes Forsaken in Generation, must be on for any following Options in this category."""
    display_name = "Playing Forsaken"
    default = False

# This is called before any manual options are defined, in case you want to define your own with a clean slate or let Manual define over them
def before_options_defined(options: dict[str, Type[Option[Any]]]) -> dict[str, Type[Option[Any]]]:
    options["Tasks_Per_Character"] = TasksPerCharacter
    options["Move_Sanity"] = MoveSanity
    options["Removed_Characters"] = RemovedCharacters
    options["Playing_Forsaken"] = PlayingForsaken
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
    groups['Global'] = [TasksPerCharacter, MoveSanity, RemovedCharacters]
    groups['Forsaken'] = [PlayingForsaken]
    return groups

def after_option_groups_created(groups: list[OptionGroup]) -> list[OptionGroup]:
    return groups
