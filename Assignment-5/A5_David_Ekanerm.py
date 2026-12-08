
# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 5: Hero Builder Toolkit
# Student Name: David Ekanem
# Date:10/04/2026
# File: hero_builder.py
#
# Description:
# A menu-driven RPG toolkit: create a hero, roll for damage,
# and level up. No recursion anywhere in this program.
# Uses: functions, parameters, default parameters, return values
# =========================================================
import random

# Step 1: create_hero()
def create_hero(name, role="Warrior"):
    return f"{name} the {role}"

# Step 2: roll_damage()
def roll_damage(weapon, bonus=0):
    base = random.randint(1, 10)
    total = base + bonus
    message = f"{weapon} deals {base} + {bonus} bonus = {total} damage!"
    return total, message

# Step 3: level_up()
def level_up(current_level, xp_earned=50):
    xp_needed = current_level * 100

    if xp_earned >= xp_needed:
        return current_level + 1
    else:
        return current_level

# Step 4: Test functions with default and custom parameters
print("Testing Hero Builder Toolkit:")

print(create_hero("Zara"))
print(create_hero("Zara", "Mage"))

print(roll_damage("Sword"))
print(roll_damage("Bow", 5))

print(level_up(1))
print(level_up(1, 150))

print("--------------------------------")

# Step 5: The Menu Loop
playing = True

while playing:
    print("\nHero Builder Toolkit")
    print("1) Create a Hero")
    print("2) Roll for Damage")
    print("3) Level Up")
    print("Q) Quit")

    choice = input("Choose an option: ")

    if choice == "1":
        name = input("Enter hero name: ")
        use_default = input("Use default role (Warrior)? (Y/N): ")

        if use_default.upper() == "Y":
            hero = create_hero(name)
        else:
            role = input("Enter role: ")
            hero = create_hero(name, role)

        print(hero + " has entered the realm!")

    elif choice == "2":
        weapon = input("Enter weapon: ")
        use_default = input("Use default bonus (0)? (Y/N): ")

        if use_default.upper() == "Y":
            total, message = roll_damage(weapon)
        else:
            bonus = int(input("Enter bonus: "))
            total, message = roll_damage(weapon, bonus)

        print(message)

    elif choice == "3":
        current_level = int(input("Enter current level: "))
        use_default = input("Use default XP (50)? (Y/N): ")

        if use_default.upper() == "Y":
            new_level = level_up(current_level)
        else:
            xp_earned = int(input("Enter XP earned: "))
            new_level = level_up(current_level, xp_earned)

        if new_level > current_level:
            print(f"Congratulations! You leveled up to level {new_level}!")
        else:
            print(f"You remain at level {current_level}. Keep earning XP!")

    elif choice.upper() == "Q":
        print("Farewell, adventurer!")
        playing = False

    else:
        print("Invalid choice. Please select 1, 2, 3, or Q.")