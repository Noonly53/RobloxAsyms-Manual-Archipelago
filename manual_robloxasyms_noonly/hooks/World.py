# Object classes from AP core, to represent an entire MultiWorld and this individual World that's part of it
from typing import Any
from worlds.AutoWorld import World
from BaseClasses import MultiWorld, CollectionState, Item, ItemClassification
from Options import OptionError

# Object classes from Manual -- extending AP core -- representing items and locations that are used in generation
from ..Items import ManualItem
from ..Locations import ManualLocation

# Raw JSON data from the Manual apworld, respectively:
#          data/game.json, data/items.json, data/locations.json, data/regions.json
#
from ..Data import game_table, item_table, location_table, region_table

# These helper methods allow you to determine if an option has been set, or what its value is, for any player in the multiworld
from ..Helpers import is_option_enabled, get_option_value, format_state_prog_items_key, ProgItemsCat, remove_specific_item

# calling logging.info("message") anywhere below in this file will output the message to both console and log file
import copy
import logging
import random
import re

########################################################################################
## Order of method calls when the world generates:
##    1. create_regions - Creates regions and locations
##    2. create_items - Creates the item pool
##    3. set_rules - Creates rules for accessing regions and locations
##    4. generate_basic - Runs any post item pool options, like place item/category
##    5. pre_fill - Creates the victory location
##
## The create_item method is used by plando and start_inventory settings to create an item from an item name.
## The fill_slot_data method will be used to send data to the Manual client for later use, like deathlink.
########################################################################################



# Use this function to change the valid filler items to be created to replace item links or starting items.
# Default value is the `filler_item_name` from game.json
def hook_get_filler_item_name(world: World, multiworld: MultiWorld, player: int) -> str | bool:
    return False

def get_games(multiworld: MultiWorld, player: int) -> list[dict]:
    """
    Which games this player has turned on. Built fresh each time instead of once in before_generate_early,
    because Universal Tracker only applies the real options from slot data AFTER before_generate_early runs
    (so a list built there would have every game turned off), and so two players of this game don't share one list.
    """
    movesanity = get_option_value(multiworld, player, "move_sanity")
    return [
        {
            "name": "Forsaken",
            "option": get_option_value(multiworld, player, "playing_forsaken"),
            "survivoramount": 2 if movesanity else 1,
            "killeramount": 1,
            "startingskins": 20
        },
        {
            "name": "DoD",
            "option": get_option_value(multiworld, player, "playing_dod"),
            "survivoramount": 1,
            "killeramount": 1,
            "startingskins": 5
        },
        {
            "name": "OM",
            "option": get_option_value(multiworld, player, "playing_om"),
            "survivoramount": 3 if movesanity else 1,
            "killeramount": 1,
            "startingskins": 0
        },
        {
            "name": "PS",
            "option": get_option_value(multiworld, player, "playing_ps"),
            "survivoramount": 2 if movesanity else 1,
            "killeramount": 1,
            "startingskins": 5
        },
        {
            "name": "JOMA",
            "option": get_option_value(multiworld, player, "playing_joma"),
            "survivoramount": 4 if movesanity else 2,
            "killeramount": 1,
            "startingskins": 10
        },
        {
            "name": "99STS",
            "option": get_option_value(multiworld, player, "playing_99sts"),
            "survivoramount": 1,
            "killeramount": 0,
            "startingskins": 2
        }
    ]

def before_generate_early(world: World, multiworld: MultiWorld, player: int) -> None:
    """
    This is the earliest hook called during generation, before anything else is done.
    Use it to check or modify incompatible options, or to set up variables for later use.
    """
    # the games list is built by get_games() wherever it's needed, so it always uses this player's final options

    
        
    pass

# Called before regions and locations are created. Not clear why you'd want this, but it's here. Victory location is included, but Victory event is not placed yet.
def before_create_regions(world: World, multiworld: MultiWorld, player: int):

    games = get_games(multiworld, player)
    games_disabled = 0
    for game in games:
        if not game["option"]:
            games_disabled += 1

    if games_disabled == len(games):
        raise OptionError("Please enable at least 1 or more games")
    
    pass

# Called after regions and locations are created, in case you want to see or modify that information. Victory location is included.
def after_create_regions(world: World, multiworld: MultiWorld, player: int):
    # Use this hook to remove locations from the world
    locationNamesToRemove: list[str] = [] # List of location names

    # Add your code here to calculate which locations to remove

    category_table = []
    sacred_categories = [
        "Win Button",
        "Forsaken Gens"
    ] # These categories will not be included in the category_table, therefore they will not be randomized if a location has any of these categories
    
    
    # Remove any location relating to a game if that said game is turned off
    for game in get_games(multiworld, player):
        if not game["option"]:
            for location in location_table:
                if game["name"] in location["category"] and location["name"] not in locationNamesToRemove:
                    locationNamesToRemove.append(location["name"])
    
    if not getattr(multiworld, "generation_is_fake", False):

        # Create a category table without any specified categories
        for location in location_table:
            if not any(category in sacred_categories for category in location["category"]) and not any(category in category_table for category in location["category"]):
                category_table.append(location["category"][1])

        locations_to_keep = []
        for category in category_table:
            # Set locations in the given category to none so there's no overlap
            locations_in_category = []
            for location in location_table:
                if category in location["category"]:
                    # Add the location to the list of the locations in said category
                    locations_in_category.append(location["name"])
                    option = get_option_value(multiworld, player, "tasks_per_survivor") if location["region"] == "Survivor Tasks" else get_option_value(multiworld, player, "tasks_per_killer")
                    if option == 0:
                        continue
                    elif "Final Task" in location["category"] and option != 11:
                        if len(locations_in_category) < option:
                            # if it doesn't have as many locations as is specified by the option, just use the max number
                            location_number = len(locations_in_category)
                        else:
                            location_number = option
                        # Choose a specified amount of locations for that category randomly
                        locations_to_keep.extend(world.random.sample(locations_in_category, location_number))
                        pass
                    elif "Final Task" in location["category"] and option == 11:
                        # If random for each is on, make it so each category has a random amount of locations based on how many locations are in the category
                        locations_to_keep.extend(world.random.sample(locations_in_category, world.random.randint(1, len(locations_in_category) if len(locations_in_category) <= 10 else 10)))
                        pass

        survivor_limit = 3
        for game in get_games(multiworld, player):
            if game["option"]:
                survivor_limit += game["survivoramount"]

        multiworld.worlds[player].options.removed_characters.value = get_option_value(multiworld, player, "removed_characters") if len(get_option_value(multiworld, player, "removed_characters")) < survivor_limit else multiworld.random.sample(sorted(get_option_value(multiworld, player, "removed_characters")), survivor_limit)
        # logging.info(get_option_value(multiworld, player, "removed_characters"))
        # Remove any locations that are not in locations_to_keep and not in any special categorys
        for location in location_table:
            if location["name"] not in locations_to_keep and not any(category in location["category"] for category in sacred_categories) and location["name"] not in locationNamesToRemove:
                locationNamesToRemove.append(location["name"])
            if any(character in location["requires"] for character in get_option_value(multiworld, player, "removed_characters")) and location["name"] not in locationNamesToRemove:
                locationNamesToRemove.append(location["name"])

        # Gensanity Amount Editing
        if get_option_value(multiworld, player, "gensanity"):
            genAmount = get_option_value(multiworld, player, "gensanity_amount")

        # Remove any Gensanity locatiosn that are above the option value
        if get_option_value(multiworld, player, "gensanity"):
            for location in location_table:
                if "Forsaken Gens" not in location.get("category", []):
                    continue
                match = re.search(r"Gen (\d+)$", location["name"])
                if match and int(match.group(1)) > genAmount:
                    locationNamesToRemove.append(location["name"])

    # logging.info(f"Locations Removed: {locationNamesToRemove}")
    
    for region in multiworld.regions:
        if region.player == player:
            for location in list(region.locations):
                if location.name in locationNamesToRemove:
                    region.locations.remove(location)

    # only the Completionist goals need the "Task Done" events; skipping them otherwise keeps generation fast
    goal_index = get_option_value(multiworld, player, "goal") or 0
    goal_name = world.victory_names[goal_index] if goal_index < len(world.victory_names) else ""
    goal_requires = world.location_name_to_location.get(goal_name, {}).get("requires", "")
    if isinstance(goal_requires, str) and "percentOfTasks" in goal_requires:
        create_task_done_events(world, multiworld, player)


TASK_DONE_EVENT = "Task Done"

def create_task_done_events(world: World, multiworld: MultiWorld, player: int) -> None:
    """
    For the Completionist goals: give every remaining check a hidden event location, in the same region,
    holding a "Task Done" event item. The event is in logic exactly when its check is, so percentOfTasks
    can just count "Task Done" items instead of re-checking hundreds of locations every time (which was
    making generation time out).
    """
    victory_names = set(getattr(world, "victory_names", []))
    task_locations = [
        location for region in multiworld.regions if region.player == player
        for location in region.locations
        if location.address is not None and location.name not in victory_names
    ]

    for task in task_locations:
        event = ManualLocation(player, f"{task.name} ({TASK_DONE_EVENT})", None, task.parent_region)
        # the task's own rule is set later by Manual, so look it up when the event is checked, not now
        event.access_rule = lambda state, task=task: task.access_rule(state)
        event.show_in_spoiler = False  # keep hundreds of these out of the spoiler log
        event.place_locked_item(ManualItem(TASK_DONE_EVENT, ItemClassification.progression, None, player=player))
        task.parent_region.locations.append(event)

    world.task_done_event_count = len(task_locations)

# This hook allows you to access the item names & counts before the items are created. Use this to increase/decrease the amount of a specific item in the pool
# Valid item_config key/values:
# {"Item Name": 5} <- This will create qty 5 items using all the default settings
# {"Item Name": {"useful": 7}} <- This will create qty 7 items and force them to be classified as useful
# {"Item Name": {"progression": 2, "useful": 1}} <- This will create 3 items, with 2 classified as progression and 1 as useful
# {"Item Name": {0b0110: 5}} <- If you know the special flag for the item classes, you can also define non-standard options. This setup
#       will create 5 items that are the "useful trap" class
# {"Item Name": {ItemClassification.useful: 5}} <- You can also use the classification directly
def before_create_items_all(item_config: dict[str, int|dict], world: World, multiworld: MultiWorld, player: int) -> dict[str, int|dict]:
    
    removed_items = []
    
    # Remove any item relating to a game if said game is turned off
    for game in get_games(multiworld, player):
        if not game["option"]:
            for item in item_table:
                if game["name"] in item.get("category", []):
                    item_config.pop(item["name"], None)
                    removed_items.append(item["name"])

    # Remove any items with the category: Survivor if move_sanity is on, or do the opposite if it's off
    if get_option_value(multiworld, player, "move_sanity") == 0:
        for item in item_table:
            if "Moves" in item.get("category", []) and item["name"] not in removed_items:
                item_config.pop(item["name"], None)
                removed_items.append(item["name"])
    elif get_option_value(multiworld, player, "move_sanity") == 1:
        for item in item_table:
            # killers are skipped: OM Executioners also have the "Survivors" category, but have no moves to replace them
            if "Survivors" in item.get("category", []) and "All Killers" not in item.get("category", []) and item["name"] not in removed_items:
                item_config.pop(item["name"], None)
                removed_items.append(item["name"])
    else:
        pass

    # Remove any characters that are chosen to be removed by the option
    for item in item_table:
        if any(character in item["name"] for character in world.options.removed_characters.value) and item["name"] not in removed_items:
            item_config.pop(item["name"], None)
            removed_items.append(item["name"])

    # Remove Killers if the slider is equal to 0
    if get_option_value(multiworld, player, "tasks_per_killer") == 0:
        for item in item_table:
            if "All Killers" in item.get("category", []) and item["name"] not in removed_items:
                item_config.pop(item["name"], None),
                removed_items.append(item["name"])
    
    item_config["Wintoken"] = world.options.wintoken_amount.value + 5

    if get_option_value(multiworld, player, "goal") != 0:
        item_config["Wintoken"] = 0
    
    return item_config

# The item pool before starting items are processed, in case you want to see the raw item pool at that stage
def before_create_items_starting(item_pool: list, world: World, multiworld: MultiWorld, player: int) -> list:


    auto_balance = is_option_enabled(multiworld, player, "auto_balance_starting_amount")
    surv_overide = True if get_option_value(multiworld, player, "override_starting_survivor_amount") != -1 else False
    killer_overide = True if get_option_value(multiworld, player, "override_starting_killer_amount") != -1 else False
    #Noonotes - Default values for when auto-balance is off
    survivorAmount = 2
    killerAmount = 1


    if auto_balance:
        #Noonotes - this sets the variables if auto_balance is on
        survivorAmount = 0
        killerAmount = 0
        gamesPlayed = 0
        startingSkins = 0

        for game in get_games(multiworld, player):
            if game["option"]:
                survivorAmount += game["survivoramount"]
                killerAmount += game["killeramount"]
                gamesPlayed += 1
                startingSkins += game["startingskins"]

        # Noonotes - use this template for other games
        # if is_option_enabled(multiworld, player, "enter game name")
        #    however much survivors/killers you want to increment. 
        #    gamesPlayed += 1    because each option is tied to one game.

    #Noonotes - Force the amount of surv/killers below a certain number, in this case... 3 surv and 2 killer
    if survivorAmount > 3:
        survivorAmount = 3

    if killerAmount > 2:
        killerAmount = 2

    if get_option_value(multiworld, player, "tasks_per_killer") == 0:
        killerAmount = 0

    if surv_overide:
        survivorAmount = get_option_value(multiworld, player, "override_starting_survivor_amount")

    if killer_overide:
        killerAmount = get_option_value(multiworld, player, "override_starting_killer_amount")

    #Noonotes - before create items starting (the function we in rn) runs after the before create items all, meaning we can just search for any character remaining in the item_pool.
    #Just make sure the item's category contains the All Survivors/Killers.
    survivors = [i for i in item_pool if "All Survivors" in world.item_name_to_item[i.name].get("category", [])]
    for character in world.random.sample(survivors, min(survivorAmount, len(survivors))):
        remove_specific_item(item_pool, character)
        multiworld.push_precollected(character)

    killers = [i for i in item_pool if "All Killers" in world.item_name_to_item[i.name].get("category", [])]
    for character in world.random.sample(killers, min(killerAmount, len(killers))):
        remove_specific_item(item_pool, character)
        multiworld.push_precollected(character)

    skins = [i for i in item_pool if "All Skins" in world.item_name_to_item[i.name].get("category", [])]
    for skin in world.random.sample(skins, min(startingSkins, len(skins))):
        remove_specific_item(item_pool, skin)
        multiworld.push_precollected(skin)

    # Change the requires of each location to require both the Survivor and their respective Moves for the location to be in logic
    if get_option_value(multiworld, player, "move_sanity") == 3:
        world.location_table = copy.deepcopy(world.location_table)
        for location in world.location_table:
            if location.get("victory") or not isinstance(location.get("requires"), str):
                continue
            location["requires"] = location["requires"].replace("OR", "AND", 1)
            location["requires"] = location["requires"].replace("(", "")
            location["requires"] = location["requires"].replace(")", "")
    return item_pool

# The item pool after starting items are processed but before filler is added, in case you want to see the raw item pool at that stage
def before_create_items_filler(item_pool: list, world: World, multiworld: MultiWorld, player: int) -> list:
    # Use this hook to remove items from the item pool
    itemNamesToRemove: list[str] = [] # List of item names

    # Add your code here to calculate which items to remove.
    #
    # Because multiple copies of an item can exist, you need to add an item name
    # to the list multiple times if you want to remove multiple copies of it.

    for itemName in itemNamesToRemove:
        item = next(i for i in item_pool if i.name == itemName)
        remove_specific_item(item_pool, item)

    return item_pool

    # Some other useful hook options:

    ## Place an item at a specific location
    # location = next(l for l in multiworld.get_unfilled_locations(player=player) if l.name == "Location Name")
    # item_to_place = next(i for i in item_pool if i.name == "Item Name")
    # location.place_locked_item(item_to_place)
    # remove_specific_item(item_pool, item_to_place)

# The complete item pool prior to being set for generation is provided here, in case you want to make changes to it
def after_create_items(item_pool: list, world: World, multiworld: MultiWorld, player: int) -> list:
    return item_pool

# Called before rules for accessing regions and locations are created. Not clear why you'd want this, but it's here.
def before_set_rules(world: World, multiworld: MultiWorld, player: int):
    pass

# Called after rules for accessing regions and locations are created, in case you want to see or modify that information.
def after_set_rules(world: World, multiworld: MultiWorld, player: int):
    # Use this hook to modify the access rules for a given location

    def Example_Rule(state: CollectionState) -> bool:
        # Calculated rules take a CollectionState object and return a boolean
        # True if the player can access the location
        # CollectionState is defined in BaseClasses
        return True

    ## Common functions:
    # location = world.get_location(location_name, player)
    # location.access_rule = Example_Rule

    ## Combine rules:
    # old_rule = location.access_rule
    # location.access_rule = lambda state: old_rule(state) and Example_Rule(state)
    # OR
    # location.access_rule = lambda state: old_rule(state) or Example_Rule(state)

# The item name to create is provided before the item is created, in case you want to make changes to it
def before_create_item(item_name: str, world: World, multiworld: MultiWorld, player: int) -> str:
    return item_name

# The item that was created is provided after creation, in case you want to modify the item
def after_create_item(item: ManualItem, world: World, multiworld: MultiWorld, player: int) -> ManualItem:
    return item

# This method is run towards the end of pre-generation, before the place_item options have been handled and before AP generation occurs
def before_generate_basic(world: World, multiworld: MultiWorld, player: int):
    pass

# This method is run at the very end of pre-generation, once the place_item options have been handled and before AP generation occurs
def after_generate_basic(world: World, multiworld: MultiWorld, player: int):
    pass

# This method is run every time an item is added to the state, can be used to modify the value of an item.
# IMPORTANT! Any changes made in this hook must be cancelled/undone in after_remove_item
def after_collect_item(world: World, state: CollectionState, Changed: bool, item: Item):
    # the following let you add to the Potato Item Value count
    # if item.name == "Cooked Potato":
    #     state.prog_items[item.player][format_state_prog_items_key(ProgItemsCat.VALUE, "Potato")] += 1
    pass

# This method is run every time an item is removed from the state, can be used to modify the value of an item.
# IMPORTANT! Any changes made in this hook must be first done in after_collect_item
def after_remove_item(world: World, state: CollectionState, Changed: bool, item: Item):
    # the following let you undo the addition to the Potato Item Value count
    # if item.name == "Cooked Potato":
    #     state.prog_items[item.player][format_state_prog_items_key(ProgItemsCat.VALUE, "Potato")] -= 1
    pass


# This is called before slot data is set and provides an empty dict ({}), in case you want to modify it before Manual does
def before_fill_slot_data(slot_data: dict, world: World, multiworld: MultiWorld, player: int) -> dict:
    return slot_data

# This is called after slot data is set and provides the slot data at the time, in case you want to check and modify it after Manual is done with it
def after_fill_slot_data(slot_data: dict, world: World, multiworld: MultiWorld, player: int) -> dict:
    return slot_data

# This is called right at the end, in case you want to write stuff to the spoiler log
def before_write_spoiler(world: World, multiworld: MultiWorld, spoiler_handle) -> None:
    pass

# This is called when you want to add information to the hint text
def before_extend_hint_information(hint_data: dict[int, dict[int, str]], world: World, multiworld: MultiWorld, player: int) -> None:

    ### Example way to use this hook:
    # if player not in hint_data:
    #     hint_data.update({player: {}})
    # for location in multiworld.get_locations(player):
    #     if not location.address:
    #         continue
    #
    #     use this section to calculate the hint string
    #
    #     hint_data[player][location.address] = hint_string
    pass

def after_extend_hint_information(hint_data: dict[int, dict[int, str]], world: World, multiworld: MultiWorld, player: int) -> None:
    pass

def hook_interpret_slot_data(world: World, player: int, slot_data: dict[str, Any]) -> dict[str, Any]:
    """
        Called when Universal Tracker wants to perform a fake generation
        Use this if you want to use or modify the slot_data for passed into re_gen_passthrough
    """
    return slot_data
