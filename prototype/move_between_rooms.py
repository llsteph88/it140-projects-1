"""Module Six Milestone starter for the simplified movement prototype."""

# A dictionary for the simplified dragon text game.
# The dictionary links a room to other rooms.
rooms = {
    "Great Hall": {"south": "Bedroom"},
    "Bedroom": {"north": "Great Hall", "east": "Cellar"},
    "Cellar": {"west": "Bedroom"},
}


# TODO: Set the player's starting room for the simplified prototype.
current_room = "Great Hall"

print("Welcome to the Simplified Dragon Text Game!")
print("Commands: 'go north', 'go south', 'go east', 'go west', or 'exit'.")
print("-" * 55)

# TODO: Create the gameplay loop required by the milestone.
# Within the loop, complete the required behavior in small steps:
#   1. Display the current room.
#   2. Prompt for a movement command or "exit".
#   3. Branch for a valid move, exit, or invalid input.
#   4. Update the room only after a valid movement command.
#   5. Continue until the required exit condition is reached.
while current_room != "exit":
    # 1. Display the current room.
    print(f"\nYou are currently in the {current_room}.")
    available_directions = ", ".join(rooms[current_room].keys())
    print(f"Available directions: {available_directions}")

    # 2. Prompt for a movement command or "exit".
    command = input("Enter your move command or 'exit': ").strip().lower()

    # Support both "go <direction>" (e.g., "go south") and "<direction>" (e.g., "south")
    if command.startswith("go "):
        direction = command[3:].strip()
    else:
        direction = command

    # 3. Branch for a valid move, exit, or invalid input.
    if command == "exit":
        current_room = "exit"
    elif direction in rooms[current_room]:
        # 4. Update the room only after a valid movement command.
        current_room = rooms[current_room][direction]
        print(f"You move {direction} into the {current_room}.")
    else:
        print("You can't go that way! Please enter a valid direction or 'exit'.")

# 5. Continue until the required exit condition is reached.
print("Thanks for playing the game. Hope you enjoyed it!")

# TODO: Run and debug all milestone cases in prototype/README.md.
