"""IT 140 Project Two: Haunted Mansion Text-Based Adventure Game."""

# Author: Laura L. Stephens


def show_instructions(game_title, villain_name, total_items):
    """Display the game objective and available movement/item commands."""
    print(f"\n{game_title}")
    print(
        f"Collect all {total_items} cursed artifacts before entering the "
        f"Ballroom and facing {villain_name}!"
    )
    print("Move commands: go north, go south, go east, go west")
    print("Item command:  get <item name>")
    print("-" * 50)


def show_status(current_room, inventory, rooms):
    """Display the player's current room, inventory, and room item if present."""
    print(f"\nYou are in the {current_room}")
    print(f"Inventory: {inventory}")

    room_data = rooms[current_room]
    if "item" in room_data:
        print(f"You see a {room_data['item']}")

    print("-" * 50)


def main():
    """Run the main gameplay loop for the Haunted Mansion adventure."""
    game_title = "Haunted Mansion Adventure"
    villain_name = "The Phantom Count"

    # 8 rooms total: Foyer (start, no item), 6 artifact rooms, and Ballroom (villain).
    rooms = {
        "Foyer": {
            "north": "Grand Hallway",
        },
        "Grand Hallway": {
            "south": "Foyer",
            "north": "Library",
            "item": "Brass Candlestick",
        },
        "Library": {
            "south": "Grand Hallway",
            "north": "Observatory",
            "item": "Silver Key",
        },
        "Observatory": {
            "south": "Library",
            "east": "Master Bedroom",
            "item": "Ancient Tome",
        },
        "Master Bedroom": {
            "west": "Observatory",
            "east": "Crypt",
            "item": "Velvet Cloak",
        },
        "Crypt": {
            "west": "Master Bedroom",
            "south": "Kitchen",
            "item": "Cursed Amulet",
        },
        "Kitchen": {
            "north": "Crypt",
            "east": "Ballroom",
            "item": "Rusty Dagger",
        },
        "Ballroom": {
            "west": "Kitchen",
            "villain": villain_name,
        },
    }

    total_items = sum(1 for room_data in rooms.values() if "item" in room_data)
    current_room = "Foyer"
    inventory = []

    show_instructions(game_title, villain_name, total_items)

    while True:
        show_status(current_room, inventory, rooms)

        command = input("Enter your move: ").strip()
        if not command:
            print("Invalid command! Please enter 'go <direction>' or 'get <item name>'.")
            continue

        parts = command.split(maxsplit=1)
        action = parts[0].lower()

        # Handle movement commands: "go <direction>"
        if action == "go":
            if len(parts) < 2 or not parts[1].strip():
                print("Please specify a direction (north, south, east, or west).")
                continue

            direction = parts[1].strip().lower()
            current_room_data = rooms[current_room]

            if direction in current_room_data:
                current_room = current_room_data[direction]
                new_room_data = rooms[current_room]

                # Check win or loss when entering the villain's room
                if "villain" in new_room_data:
                    if len(inventory) == total_items:
                        print(
                            f"\nCongratulations! You collected all {total_items} "
                            f"artifacts and banished {new_room_data['villain']}!"
                        )
                    else:
                        print(
                            f"\n{new_room_data['villain']} traps your soul in the "
                            f"mansion before you gather all {total_items} items... GAME OVER!"
                        )
                    print("Thanks for playing the game. Hope you enjoyed it.")
                    break
            else:
                print("You can't go that way!")

        # Handle item collection commands: "get <item name>"
        elif action == "get":
            if len(parts) < 2 or not parts[1].strip():
                print("Please enter an item name after 'get'.")
                continue

            requested_item = parts[1].strip().lower()
            current_room_data = rooms[current_room]
            room_item = current_room_data.get("item")

            if room_item and room_item.lower() == requested_item:
                inventory.append(room_item)
                del current_room_data["item"]
                print(f"{room_item} retrieved!")
            else:
                print(f"Can't get {parts[1].strip()}!")

        # Handle unrecognized commands
        else:
            print("Invalid command! Use 'go <direction>' or 'get <item name>'.")


if __name__ == "__main__":
    main()
