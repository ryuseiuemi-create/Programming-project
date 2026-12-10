[stone_tablet.py](https://github.com/user-attachments/files/36138061/stone_tablet.py)
# Author: FAN Chunyu
# Date: 2026/10/13
# Short description:

# Author: FAN Chunyu
# PBL Project - Step 3: Claiming the Stone Tablet

def stoneTabletPuzzle(health, inventory):
    print("\n========== STEP 3: STONE TABLET ==========")
    print("With the lamp, you discover an ancient stone tablet.")

    print("Some kind of code is written on the Stone Tablet: 1 = 49, 2 = 50, 3 = 51, 4 = 52, 5 = 53, 6 = 54")

    code = [51, 49, 54]
    secret = ""

    for number in code:
        secret += chr(number)

    print("Decode this message:", code)

    while health > 0:
        answer = input("Enter the secret code: ").strip()

        if answer.lower() == "help":
            print("HP:", health)
            print("Inventory:", inventory)

        elif answer.lower() == "exit game":
            return health, "", True

        elif answer == secret:
            print("Correct! You found the Stone Tablet!")

            if "Stone Tablet" not in inventory:
                inventory.append("Stone Tablet")

            return health, secret, False

        else:
            health = max(0, health - 20)
            print("Wrong! You lost 20 HP.")
            print("HP:", health)

    print("GAME OVER!")
    return health, "", False


if __name__ == "__main__":
    health = 100
    inventory = ["Lamp"]

    health, secret_word, exit_game = stoneTabletPuzzle(health, inventory)

    print("\nFinal HP:", health)
    print("Inventory:", inventory)
    print("Secret code:", secret_word)
