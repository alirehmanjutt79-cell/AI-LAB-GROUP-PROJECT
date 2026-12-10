import os
import time

def clear_screen():
    """Clears the terminal screen depending on the OS."""
    os.system('cls' if os.name == 'nt' else 'clear')

def show_instructions():
    """Displays the main menu and game controls."""
    print("==============================================")
    print("         CASTLE ESPIONAGE: THE ESCAPE         ")
    print("==============================================")
    print("Commands:")
    print("  go [north / south / east / west]")
    print("  get [item_name]")
    print("  help")
    print("  exit")
    print("----------------------------------------------")
    print("Objective: Collect the KEY and the POTION.")
    print("Navigate safely to the Sanctuary to win!")
    print("Avoid the Guard room unless you are prepared.")
    print("==============================================")
    input("\nPress Enter to begin your escape...")

def main():
    # The game map: Rooms connected via directions, containing optional items
    rooms = {
        'Dungeon': {
            'description': 'You wake up in a damp, cold cell. The iron door is slightly ajar.',
            'east': 'Hallway',
            'item': 'potion'
        },
        'Hallway': {
            'description': 'A long stone corridor lit by flickering torches.',
            'west': 'Dungeon',
            'north': 'Armory',
            'east': 'Guard Room',
            'south': 'Kitchen'
        },
        'Armory': {
            'description': 'Racks of rusted swords line the walls. A small chest sits in the corner.',
            'south': 'Hallway',
            'item': 'key'
        },
        'Kitchen': {
            'description': 'It smells of stale bread and old soup. Flies buzz around a table.',
            'north': 'Hallway'
        },
        'Guard Room': {
            'description': 'The main barracks. A massive elite guard blocks the exit to the east!',
            'west': 'Hallway',
            'east': 'Sanctuary'
        },
        'Sanctuary': {
            'description': 'The castle courtyard. Fresh air hits your face. You are free!'
        }
    }

    # Tracking game states
    current_room = 'Dungeon'
    inventory = []
    message = ""

    clear_screen()
    show_instructions()

    # Main gameplay loop
    while True:
        clear_screen()

        # 1. Print the player's current status
        print(f"Location: {current_room}")
        print(f"Inventory: {inventory}")
        print("-" * 40)
        print(rooms[current_room]['description'])
        print("-" * 40)

        # Display feedback message from the previous turn
        if message:
            print(f"​​💡 {message}")
            message = "" # Reset message

        # Check for immediate room-based event conditions (e.g., Boss/Guard room)
        if current_room == 'Guard Room':
            if 'key' in inventory and 'potion' in inventory:
                print("\nYou use the POTION to turn invisible and slip past the guard!")
                print("\nYou use the KEY to open the heavy steel door to the East!")
                input("\nPress Enter to slide through the door...")
                current_room = 'Sanctuary'
                continue
            else:
                print("\n❌ GAME OVER: The guard spotted you unprepared! You were captured.")
                break

        # Check for Victory condition
        if current_room == 'Sanctuary':
            print("\n🎉 CONGRATULATIONS! You successfully escaped the castle!")
            break

        # 2. Get and parse player action input
        user_input = input("\nWhat will you do? -> ").strip().lower()
        parts = user_input.split(maxsplit=1)

        if not parts:
            continue

        command = parts[0]
        argument = parts[1] if len(parts) > 1 else ""

        # 3. Process commands
        if command == 'exit':
            print("Thanks for playing!")
            break

        elif command == 'help':
            message = "Commands: 'go [direction]', 'get [item]', 'exit'"

        elif command == 'go':
            if argument in rooms[current_room]:
                current_room = rooms[current_room][argument]
                message = f"You walked {argument}."
            else:
                message = "You can't go that way!"

        elif command == 'get':
            if 'item' in rooms[current_room] and rooms[current_room]['item'] == argument:
                inventory.append(argument)
                message = f"You picked up the {argument.upper()}!"
                del rooms[current_room]['item'] # Remove item from room data once taken
            else:
                message = f"There is no '{argument}' here to pick up."

        else:
            message = "Invalid command. Try typing 'go north' or 'get key'."

if __name__ == "__main__":
    main()
