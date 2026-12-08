# ============================================================
# ITSS 3311 - Final Project: Text Adventure Game
# Student Name: David Ekanem
# Date: December 3, 2026
# File: escape_haunted_school.py
#
# Description:
# A text adventure based on my original Choose Your Own Adventure
# story. The player explores a haunted school with Michael, makes
# decisions, searches for a green key, and tries to escape.
#
# AI assistance disclosure:
# AI helped debug and organize parts of the Python structure,
# including input validation, navigation history, key tracking,
# and test cases. The original story and characters are based on
# my own CYOA project.
# ============================================================

# ------------------------- STORY DATA ------------------------
STORY = {
    "start": (
        "You are attending Welcome Week at UTD. You are in the cafeteria "
        "making new friends when the lights suddenly go out. A scream "
        "echoes through the room. You need to escape!"
    ),
    "locked_door": (
        "You push through the crowd toward the cafeteria door, but it is "
        "locked. The screams are getting louder. You need another way out."
    ),
    "window": (
        "You climb through the slightly open window and escape into the "
        "hallway. Michael, a friend you met during Welcome Week, follows you."
    ),
    "hallway": (
        "You and Michael walk through the dark hallway. You hear another "
        "scream coming from a nearby classroom."
    ),
    "classroom": (
        "You enter the classroom to investigate. Michael finds a green key "
        "inside a desk. Footsteps approach the door."
    ),
    "stairs": (
        "You and Michael continue down the hallway and find a staircase. "
        "You must decide which floor to explore."
    ),
    "library": (
        "You go upstairs and discover the library. While searching for a "
        "way out, you find a map showing a strange symbol on the other side "
        "of the school."
    ),
    "storage": (
        "You go downstairs and discover the gym and storage area. You find "
        "a map hidden behind a desk. It shows a strange symbol on the other "
        "side of the school."
    ),
    "gate": (
        "Following the map, you arrive at a large metal gate. It is locked, "
        "but you notice a keyhole. You remember the green key from the classroom."
    ),
    "final_choice": (
        "The green key unlocks the gate. You and Michael reach a maintenance "
        "hallway and see two doors. One has an EXIT sign; the other is mysterious."
    ),
}

# Each choice contains the text shown to the player and the next story path.
CHOICES = {
    "start": [
        ("Take the cafeteria door", "locked_door"),
        ("Escape through the window", "window"),
    ],
    "locked_door": [("Try the window instead", "window")],
    "window": [("Continue into the hallway", "hallway")],
    "hallway": [
        ("Investigate the scream", "classroom"),
        ("Keep walking", "stairs"),
    ],
    "classroom": [
        ("Take the green key", "stairs"),
        ("Leave the key", "stairs"),
    ],
    "stairs": [
        ("Go upstairs", "library"),
        ("Go downstairs", "storage"),
    ],
    "library": [("Follow the map", "gate")],
    "storage": [("Follow the map", "gate")],
    "final_choice": [
        ("Take the door with the EXIT sign", "escaped"),
        ("Check the other door", "captured"),
    ],
}

# At least three different endings are required by the project.
ENDINGS = {
    "escaped": (
        "You push open the exit door and step outside. You and Michael "
        "have escaped the haunted school! You survived Welcome Week."
    ),
    "caught": (
        "You enter the maintenance hallway without the key. The masked "
        "man finds you, and your escape attempt fails."
    ),
    "captured": (
        "You open the mysterious door and encounter the masked man. "
        "You are unable to escape the haunted school."
    ),
}

# ---------------------- GAME STATE ---------------------------
# 'choices' stores the previous path and key status so the player can go back.
choices = []
has_key = False


# ---------------------- REQUIRED FUNCTIONS -------------------
def get_name():
    """Prompts for and returns a non-empty player name."""
    while True:
        name = input("What is your name? ").strip()
        if name:
            return name
        print("Name cannot be empty. Please try again.")


def print_welcome(name):
    """Prints the welcome message, rules, and start prompt."""
    print("\n========================================")
    print("       ESCAPE THE HAUNTED SCHOOL")
    print("========================================")
    print(f"Welcome, {name}!")
    print("You are trapped inside a haunted school with your friend Michael.")
    print("Choose a numbered option to move through the story.")
    print("Enter 0 to go back or -1 to restart the game.")
    print("Some decisions affect whether you can escape.")
    input("\nPress Enter to begin...")


def start_game():
    """Resets the game state and returns the first story path."""
    global has_key
    choices.clear()
    has_key = False
    print("\nYour adventure begins...")
    return "start"


def get_story(path):
    """Returns the story text for the current path."""
    return STORY.get(path, "Story not found.")


def get_choices(path):
    """Returns the available choices for the current path."""
    global has_key

    # The gate options change depending on whether the player found the key.
    if path == "gate":
        if has_key:
            return [
                ("Use the green key", "final_choice"),
                ("Try the maintenance hallway", "caught"),
            ]
        return [
            ("Return to the classroom to search for the key", "classroom"),
            ("Try the maintenance hallway without the key", "caught"),
        ]

    return CHOICES.get(path, [])


def make_choice(path):
    """Displays a scene, validates input, updates state, and returns next path."""
    global has_key

    print("\n" + get_story(path))
    available_choices = get_choices(path)

    for number, choice in enumerate(available_choices, start=1):
        print(f"{number}. {choice[0]}")

    print("0. Go back")
    print("-1. Restart game")

    while True:
        try:
            answer = int(input("Enter your choice: "))
        except ValueError:
            print("Please enter a whole number.")
            continue

        if answer == -1:
            choices.clear()
            return "__RESTART__"

        if answer == 0:
            if choices:
                previous_path, previous_key_status = choices.pop()
                has_key = previous_key_status
                return previous_path
            print("You are already at the beginning!")
            continue

        if 1 <= answer <= len(available_choices):
            # Save the current path and key status before moving forward.
            choices.append((path, has_key))
            selected_text, next_path = available_choices[answer - 1]

            # Track the player's decision to take or leave the green key.
            if path == "classroom":
                has_key = (answer == 1)

            return next_path

        print("Invalid choice. Select one of the listed numbers.")


def play_again():
    """Returns Y or N based on whether the player wants another game."""
    while True:
        answer = input("\nWould you like to play again? (Y/N): ").strip().upper()
        if answer in ("Y", "N"):
            return answer
        print("Please enter Y or N.")


def print_end_message(name, ending):
    """Prints the message for the ending the player reached."""
    print("\n========================================")
    print("                 THE END")
    print("========================================")
    print(f"{name}, here is how your adventure ended:")
    print(ENDINGS.get(ending, "The adventure has ended."))


# ---------------------- MAIN GAME LOOP -----------------------
def main():
    """Runs the complete text adventure game."""
    name = get_name()
    print_welcome(name)
    replay = "Y"

    while replay == "Y":
        current_path = start_game()

        while current_path not in ENDINGS:
            current_path = make_choice(current_path)
            if current_path == "__RESTART__":
                # Break to the outer loop, which resets the game state.
                current_path = "start"
                break

        if current_path in ENDINGS:
            print_end_message(name, current_path)
            replay = play_again()

    print(f"\nThank you for playing, {name}!")


# ---------------------- SIMPLE FUNCTION TESTS ----------------
# These assertions are optional in the assignment but check dictionary lookups.
assert get_story("start") == STORY["start"]
assert get_choices("start") == CHOICES["start"]
assert len(ENDINGS) >= 3


# Run the game only when this file is executed directly.
if __name__ == "__main__":
    main()
