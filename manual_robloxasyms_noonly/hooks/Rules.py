from typing import Optional
from worlds.AutoWorld import World
from ..Helpers import clamp, get_items_with_value, get_option_value
from BaseClasses import MultiWorld, CollectionState

import re

# Sometimes you have a requirement that is just too messy or repetitive to write out with boolean logic.
# Define a function here, and you can use it in a requires string with {function_name()}.
def overfishedAnywhere(world: World, state: CollectionState, player: int):
    """Has the player collected all fish from any fishing log?"""
    for cat, items in world.item_name_groups:
        if cat.endswith("Fishing Log") and state.has_all(items, player):
            return True
    return False

# You can also pass an argument to your function, like {function_name(15)}
# Note that all arguments are strings, so you'll need to convert them to ints if you want to do math.
def anyClassLevel(state: CollectionState, player: int, level: str):
    """Has the player reached the given level in any class?"""
    for item in ["Figher Level", "Black Belt Level", "Thief Level", "Red Mage Level", "White Mage Level", "Black Mage Level"]:
        if state.count(item, player) >= int(level):
            return True
    return False

# You can also return a string from your function, and it will be evaluated as a requires string.
def requiresMelee():
    """Returns a requires string that checks if the player has unlocked the tank."""
    return "|Figher Level:15| or |Black Belt Level:15| or |Thief Level:15|"

def moveReq(world: World, multiworld: MultiWorld, state: CollectionState, player: int, char: str, move1: str = "", move2: str = "",
            move3: str = "", move4: str = "", move5: str = "", move6: str = ""):
    char = char.strip()
    moves = [m.strip() for m in (move1, move2, move3, move4, move5, move6)]
    if get_option_value(multiworld, player, "move_sanity") == 3:
        return state.has(char, player) and all(state.has(m, player) for m in moves)
    return state.has(char, player) or any(state.has(m, player) for m in moves)

def percentOfTasks(world: World, multiworld: MultiWorld, state: CollectionState, player: int, percentage: int) -> bool:
    """
    Completionist goals: true once at least `percentage` % of this player's checks are in logic.
    Use it in a requires like {percentOfTasks(70)}; change the number in locations.json to tweak a goal.
    Counts every real check the player has (tasks, gensanity, moves...), not the Win buttons or events.
    Logic can only see items, so this means "enough tasks are doable", not "enough tasks are done".
    """
    import math

    # the list of checks doesn't change once generation reaches the rules, so build it once per player
    task_locations = getattr(world, "_percent_goal_locations", None)
    if task_locations is None:
        task_locations = [
            location for location in multiworld.get_locations(player)
            if location.address is not None and location.name not in world.victory_names
        ]
        world._percent_goal_locations = task_locations

    needed = math.ceil(len(task_locations) * clamp(percentage, 1, 100) / 100)

    reachable = 0
    for location in task_locations:
        if location.can_reach(state):
            reachable += 1
            if reachable >= needed:
                return True
    return reachable >= needed
