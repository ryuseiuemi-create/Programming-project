# Author: FAN Chunyu
# PBL Project - Step 3: Claiming the Stone Tablet

from health_inventory import get_player_input, take_damage, save_inventory
from ascii_art import show_tablet, show_number_chart, show_stone_tablet_found


def stoneTabletPuzzle(health, inventory, file_name="status.txt"):
    if health <= 0:
        return health, "", False

    print("\n========== STEP 3: STONE TABLET ==========")
    print("With the lamp, you discover an ancient stone tablet.")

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
            return health, "", True

        elif answer.lower() == "hint":
            show_number_chart()

        elif answer == secret:
            print("Correct! You found the Stone Tablet!")

            if "Stone Tablet" not in inventory:
                inventory.append("Stone Tablet")

            save_inventory(inventory, file_name)
            show_stone_tablet_found()

            return health, secret, False

        else:
            print("Wrong! You lost 20 HP.")
            health = take_damage(health)

    print("GAME OVER!")
    return health, "", False
