        return total / rounds
    except ZeroDivisionError:
        return 0


# Step 3: Load the hero safely
def load_hero(filename):
    hero = None
    try:
        with open(filename, "r") as f:
            line = f.read().strip()

        name, role, hero_id, email = line.split(",")

    except FileNotFoundError:
        print("No saved hero found. Using a guest hero.")

    except ValueError:
        print("Save file is damaged. Using a guest hero.")

    else:
        hero = {"name": name, "role": role}

    finally:
        print("Guild records check complete.")

    return hero


# Step 4: Run the battle and print the report
def run_battle(weapon, bonus, rounds):
    total = 0

    for n in range(1, rounds + 1):
        damage, message = roll_damage(weapon, bonus)
        print(f"Round {n}: {message}")
        total = total + damage

    return total


def print_report(hero, level, rounds, total, average, new_level):
    print()
    print("===== BATTLE REPORT =====")
    print(f"Hero: {hero['name']} the {hero['role']}")
    print(f"Level: {level}")
    print(f"Rounds fought: {rounds}")
    print(f"Total damage: {total}")
    print(f"Average damage per round: {average:.1f}")

    if new_level > level:
        print(f"LEVEL UP! {hero['name']} is now level {new_level}!")

    print("=========================")


# Step 5: Tests
def test_average_normal():
    assert average_damage(30, 3) == 10


def test_average_zero_rounds():
    assert average_damage(25, 0) == 0


def test_average_negative_total():
    raised = False
    try:
        average_damage(-5, 2)
    except AssertionError:
        raised = True

    assert raised, "Negative total should have raised AssertionError"


def test_level_up():
    assert level_up(1, 100) == 2
    assert level_up(1, 50) == 1


def run_tests():
    test_average_normal()
    test_average_zero_rounds()
    test_average_negative_total()
    test_level_up()
    print("All tests passed!")


# Step 6: Main program
def main():
    run_tests()
    print("Welcome to Hero Builder Part 3: Battle Report!")

    hero = load_hero(SAVE_FILE)

    if hero is None:
        hero = {"name": "Guest", "role": "Warrior"}

    level = get_level()
    rounds = get_rounds()
    bonus = level // 5

    total = run_battle("Sword", bonus, rounds)
    average = average_damage(total, rounds)
    new_level = level_up(level, total * 10)

    print_report(hero, level, rounds, total, average, new_level)


# DEBUG NOTE:
# I initially had an issue with my for loop because it was
# not running the correct number of rounds. I found the bug
# by testing a battle with 3 rounds. I fixed it by changing
# the range to range(1, rounds + 1) so every round runs.
