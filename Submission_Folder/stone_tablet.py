# Author: FAN Chunyu
# PBL Project - Step 3: Claiming the Stone Tablet

from Health_Bar_Inventory import*
from ASCII_art import*


def stoneTabletPuzzle(health, inventory, file_name="Status.txt"):
    if health <= 0:
        return health, inventory

    print("\n========== STEP 3: STONE TABLET ==========")
    print("With the lamp, you discover an ancient stone tablet.")
    print("Suddenly, the stone door closes behind you.")
    print("You are trapped inside the chamber!")

    print("Some kind of code is written on the Stone Tablet: 1 = 49, 2 = 50, 3 = 51, 4 = 52, 5 = 53, 6 = 54")

    code = [51, 49, 54]
    secret = ""

    for number in code:
        secret += chr(number)

    show_tablet("51 49 54")
    print("Type 'hint' to see the ASCII number chart.")

    while health > 0:
        answer = get_player_input(
            "Enter the secret code: ", health, inventory
        )

        if answer.lower() == "exit game":
            return health, inventory

        elif answer.lower() == "hint":
            show_number_chart()

        elif answer == secret:
            print("Correct! You found the Stone Tablet!")

            if "Stone Tablet" not in inventory:
                inventory.append("Stone Tablet")

            save_inventory(inventory, file_name)
            show_stone_tablet_found()

            print("The door is still locked.")
            print("You notice a tablet-shaped slot on the door.")
            print("Type 'use stone tablet' to open the door.")

            while True:
                action = get_player_input(
                    "What would you like to do? ", health, inventory
                ).lower()

                if action == "exit game":
                    return health, inventory

                elif action == "use stone tablet" and "Stone Tablet" in inventory:
                    print("You place the Stone Tablet into the slot.")
                    print("The stone door opens. You escaped the chamber!")
                    return health, inventory, False

                else:
                    print("The door is still locked. Try using the Stone Tablet.")

        else:
            print("Wrong! You lost 20 HP.")
            health = take_damage(health)

    print("GAME OVER!")
    return health, inventory


def test_play():
    health = 100
    inventory = []
    stoneTabletPuzzle(health, inventory)
