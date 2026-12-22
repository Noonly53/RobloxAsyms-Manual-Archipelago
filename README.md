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
- Break in and Steal Thingz
- Just one More Asym
- 99 Seconds to Survive

## Archipelago Information

### Goal Options

- Collect an amount of Macguffins named 'Wintokens'
- Collect all of your Survivors and Killers
- Complete a percentage of Challenges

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

### General

#### Tasks Per Character
- A slider to choose how many challenges you want to do for each character
    - Some characters don't have 10 tasks, and will generalize to their highest value
    - There is an option to have a random amount of task for each individual character
        - As an example: Noob could have 5 tasks and 007n7 could have 3
    - These are chosen randomly, so each generation will have different tasks

#### Move Sanity
- An option to change the logic of tasks for Survivors NOT KILLERS
    - Off: The items in the multiworld will only be the Survivors and the locations will only require the survivor connected to them
    - On: The items will be replaced with each Survivor's Individual moves, meaning you can only use their moves if you have them unlocked
    - Both: Both the Survivors and their Moves will be included as items, meaning both logic will work seperately
        - For example: You can do every task for Noob if you have Noob, but only 1 task if you have Bloxy Cola
    - Both, Connected: Both the Survivors and their Moves will be included as items, however you will require the Survivor and their moves for a given location
        - Currently somewhat bugged logic, be careful with this option
- Currently only supports Forsaken, Outcome Memories, Pursuitcore, JOMA

### Forsaken

#### Gensanity
- Adds each individual Map for forsaken as a Progression Item
- Adds a specified amount of locations for completing a Generator on each map
    - This is chosen by a seperate slider

##### Credits
###### Noonly - Lead Programmer, Planner and Founder
###### Studmuffin2227 - Secondary Programmer, Icon creator and Supervisor
###### Doofnugget - Secondary tester and Supervisor, DoD Task Recommender
###### Bellflower - Lead BIAST Planner
###### H4Z3L - Lead JOMA Planner
###### DB - Lead Trap creator, Inspiritation 
###### Chat GPT - Being useless because no ai was used in the creation of this AP :3