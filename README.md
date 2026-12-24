# RobloxAsyms Random Tasks Archipelago

<p align="center">
  <img src="./manual_robloxasyms_noonly/icons/robloxasym.png" width="400">
</p>

## General Information

- **This archipelago is a manual: this means that every check is sent manually rather than automatically by a client. You yourself must hold yourself accountable to sending the checks when you feel you have completed them.**

- **Each game can be turned off or on via options, meaning you don't have to play all at once and can choose which games you'd like to include**

- If this is your first time using a manual client, please read through our [Setup Guide](./manual_robloxasyms_noonly/docs/setup_en.md)

### Implemented Games

- Forsaken
- Die of Death
- Outcome Memories
- Pursuitcore
- Just one More Asym
- 99 Seconds to Survive

## Archipelago Information

### Goal Options

- Collect an amount of Macguffins named 'Wintokens'
- Complete 70% of Tasks
- Complete 90% of Tasks
- Collect 70% of your Survivors

### Items

- Survivors - Progression
- Killers - Progression
- Survivor and Killer Skins - Filler
- Small Gameplay Traps - Trap

#### Optional Items

- Maps - Progression
- Survivor Moves - Progression / Useful
    - Currently Dusekkar's Omniscience is just Useful because it does NOTHING

### Locations

- Challenges for each character

#### Optional Locations

- Gen Completions for Forsaken on specified maps
- General Tasks for each game

## Yaml Options

### Goal Type

#### Wintokens
- Adds a selected amount of Wintokens to the item pool that are required to goal
- The Wintokens do nothing in game, once you have the amount specified by a slider called Wintoken Amount, you have goaled
    - The more wintokens you have, the longer your gameplay will be
#### Completionist
- Requires you to complete either 70% of all Locations or 90% of all Locations
- You can track this by looking at the Win Location in the Win Button category
#### Survivor Completionist
- Requires you to collect 70% of your Survivors, if you want your macguffins to be impactful

### General

#### Tasks Per Character
- Two sliders for Killers and Survivors to choose how many tasks each group of characters will have
    - Some characters don't have 10 tasks, and will generalize to their highest value
        - This includes survivors for Die of Death, and 99 Seconds to Survive
    - There is an option to have a random amount of task for each individual character
        - As an example: Noob could have 5 tasks and 007n7 could have 3
    - These are chosen randomly, so each generation will have different tasks
    - Setting the Killer Tasks to 0 will disable Killers in generation, meaning you will not have to play them

#### Move Sanity
- An option to change the logic of tasks for Survivors NOT KILLERS
    - Off: The items in the multiworld will only be the Survivors and the locations will only require the survivor connected to them
    - On: The items will be replaced with each Survivor's Individual moves, meaning you can only use their moves if you have them unlocked
    - Both: Both the Survivors and their Moves will be included as items, meaning both logic will work seperately
        - For example: You can do every task for Noob if you have Noob, but only 1 task if you have Bloxy Cola
    - Both, Connected: Both the Survivors and their Moves will be included as items, however you will require the Survivor and their moves for a given location
        - Currently somewhat bugged logic, be careful with this option
- Currently supports Forsaken, Outcome Memories, Pursuitcore, JOMA

#### Removed Characters
- An option to remove specified characters from being included in generation
    - There is a soft cap of removing 4 characters, so you can't just remove every character
        - This cap increases for each game added
    - Each character is formatted as: [game name] - [game character]

### Forsaken

#### Gensanity
- Adds each individual Map for forsaken as a Progression Item
- Adds a specified amount of locations for completing a Generator on each map
    - This is chosen by a seperate slider

### Die of Death

#### Synergies
- Adds the Die of Death Synergies as recievable items with their own Tasks
    - Typically off due to how rare they are

##### Credits
###### Noonly - Lead Programmer, Planner and Founder
###### Studmuffin2227 - Secondary Programmer, Icon creator and Supervisor
###### Doofnugget - Secondary tester and Supervisor, DoD Task Recommender
###### Bellflower - Lead BIAST Planner
###### H4Z3L - Lead JOMA Planner
###### DB - Lead Trap creator, Inspiration
###### Chat GPT - Being useless because no ai was used in the creation of this AP :3