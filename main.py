# Hirofumi E. Suzuki

import random

#function for updated area and random dialogue for movement
def moving_dialogue(movement, currentRoom, rooms):
    newRoom = rooms[currentRoom][movement]
    random_number = random.randint(1, 3)
    if random_number == 1:
        print("You walked courageously towards {}".format(newRoom))
    elif random_number == 2:
        print("You've bravely went into {}".format(newRoom))
    else:
        print("You fearlessly went to {}".format(newRoom))
    return newRoom

#function for showing instructions
def show_instructions():
    # Print the main menu and the commands
    print("Dragon Quest: Shadows of Eldoria\n")
    print("Set in the high-fantasy realm of Eldoria, a land plagued by monsters and ancient curses,")
    print("you are a young warrior on a quest to restore peace. Legend tells of a cursed dragon,")
    print(
        "once a guardian of the land, now corrupted by dark magic. Your mission is to explore various regions of Eldoria,")
    print("collect six sacred relics, and use them to purify the dragon and lift the curse. Travel across forests,")
    print(
        "mountains, ruins, and towns. But beware, if you face the dragon without the relics, your journey will end in tragedy\n")
    print("Move commands: South, North, East, West")
    print("Add to Inventory: type 'Item' \n")

#function for showing the player`s status
def show_status(currentRoom, inventory, rooms):
    # Show current room and inventory
    print(f"You are currently in the {currentRoom}")
    print(f"Inventory: {inventory}")
    print("You can move to the following directions: ")

    directions = rooms[currentRoom]

    # Loop through directions and print only the direction (excluding 'Item')
    for action in directions:
        if action != 'Item':  # Skip the 'Item' key
            print(f"  Go {action}")


def main():
    show_instructions()

    # A dictionary for the simplified dragon text game
    rooms = {
        'Village of Beginnings': {
            'West': 'Sacred Springs',
            'East': 'Crystal Cavern',
            'North': 'Mystic Forest',
            'South': 'Sunken Ruins',
            'Item': None  # No item at the start
        },
        'Crystal Cavern': {
            'West': 'Village of Beginnings',
            'North': 'Desert of Echoes',
            'Item': 'Crystal Shard'
        },
        'Desert of Echoes': {
            'South': 'Crystal Cavern',
            'Item': 'Sapphire Sand'
        },
        'Sacred Springs': {
            'East': 'Village of Beginnings',
            'Item': 'Healing Waters'
        },
        'Sunken Ruins': {
            'North': 'Village of Beginnings',
            'East': 'Forgotten Tower',
            'Item': 'Ancient Idol'
        },
        'Forgotten Tower': {
            'West': 'Sunken Ruins',
            'Item': 'Arcane Scroll'
        },
        'Mystic Forest': {
            'South': 'Village of Beginnings',
            'East': 'Dragon\'s Lair',
            'Item': 'Emerald Leaf'
        },
        'Dragon\'s Lair': {
            'West': 'Mystic Forest',
            'Item': None  # No item in Dragon's Lair
        }
    }

    inventory = []
    currentRoom = 'Village of Beginnings'
    playing = True

    # Game loop
    while playing:
        if currentRoom == 'Dragon\'s Lair':
            if len(inventory) == 6:
                print('You have found the dragon! You purify the dragon... YOU WIN!')
                playing = False
                break
            else:
                print('You see a Dragon! but you lack the necessary items to defeat it.\nGAME OVER!')
                playing = False
                break
        show_status(currentRoom, inventory, rooms)

        if rooms[currentRoom]['Item']:  # Check if there's an item in the room
            print(f"You see a {rooms[currentRoom]['Item']}")

        # Get user input for the next move
        moves = str.capitalize(input("Enter your move: "))

        if moves == "Exit":
            playing = False
        elif moves in rooms[currentRoom] and moves != 'Item':
            currentRoom = moving_dialogue(moves, currentRoom, rooms)
        elif moves == 'Item' and rooms[currentRoom]['Item']:
            print(f"You have acquired {rooms[currentRoom]['Item']}")
            inventory.append(rooms[currentRoom]['Item'])
            rooms[currentRoom]['Item'] = None  # Remove the item from the room
        else:
            print('Invalid Move!')

        print("-------------------------\n")

    print('\nthank you for playing the game!!!')
# Start the game
main()
