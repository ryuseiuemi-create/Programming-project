from Health_Bar_Inventory import*
from ASCII_art import*

def treasure_keys():
    '''Import random, Give item keys, and Generate treasure door passcode'''
    import random
    item1_lamp_key_element = "123"
    item2_stone_tablet_key_element = "456"
    lamp_key = random.choice(item1_lamp_key_element)
    stone_tablet_key = random.choice(item2_stone_tablet_key_element)
    treasure_door_passcode = str(ord(lamp_key)) + str(ord(stone_tablet_key))
    key_list = [lamp_key, stone_tablet_key, treasure_door_passcode]
    return key_list

def load_saved_data():
    '''Load saved data'''
    saved_data = {}
    with open("SavedData.txt", "r", encoding="UTF-8") as past_data_file:
        for line in past_data_file:
            line = line.strip()
            if line.endswith(":"):
                player_name = line.strip(":")
                saved_data[player_name] = {}

            elif "=" in line:
                key, value = line.split("=")
                saved_data[player_name][key.strip()] = int(value.strip())
    return saved_data

def player_check(name):
    '''Check the players play history'''
    while True:
        player_check = input("Have you played this game on this device before? (y/n): ")
        match = 0
        if player_check == "y":
            with open("SavedData.txt", "r", encoding = "UTF-8") as player_history:
                for line in player_history:
                    if line.strip() == name + ":":
                        match += 1
            break
        elif player_check == "n":
            print("Welcome to Treasure Hunt In The Pyramid!")
            break
        else:
            print("Please enter y or n")
    return match

def inherit_record(name, match, saved_data):
    '''Ask if the player wants to inherit past data/record'''
    if match != 0 and name in saved_data:
        while True:
            inherit_choice = input("Do you want to inherit the Record? (y/n): ")
            if inherit_choice == "y":
                print(f"Data Loaded! {name}:{saved_data[name]}")
                return "y"
            elif inherit_choice == "n":
                print("A new record will be saved at the end of the game!")
                return "n"
            else:
                print("Please enter y or n")
    return "n"

def unlock_treasure_door(key_list, health, inventory):
    '''Check the passcode and unlock the treasure door'''
    show_door(inventory)
    while health > 0:
        treasure_door_guess = get_player_input("Enter a passcode(Hint:Check the number on the items): ", health, inventory).replace(" ", "")

        if key_list[2] == treasure_door_guess:
            print("Passcode match!")
            print("You claimed a treasure! You Win!")
            inventory.append("Treasure")
            save_inventory(inventory)
            show_treasure()
            break
        else:
            print("The door did not open... Try again!")
            print("-20 HP")
            health = take_damage(health)
    return health, inventory

def ask_replay():
    '''Ask whether the player wants to play again'''
    while True:
        continue_decision = input("Would you like to try again? Continue/Exit game: ").strip().capitalize()

        if continue_decision == "Exit game":
            print("Thank you for playing this game! See you next time!")
            show_goodbye()
            return "exit game"

        elif continue_decision == "Continue":
            return True

        else:
            print("Invalid input! Please type in Continue or Exit game!")

def update_record(name, saved_data, HP, inherit_choice):
    '''Update player record'''
    if name not in saved_data or inherit_choice == "n":
        saved_data[name] = {"Highest Record:HP": 0,"Game Cleared": 0,"Game Failed": 0}
    if HP > 0:
        saved_data[name]["Game Cleared"] += 1
        if HP > saved_data[name]["Highest Record:HP"]:
            saved_data[name]["Highest Record:HP"] = HP
    else:
        saved_data[name]["Game Failed"] += 1
    return saved_data

def show_score(name, saved_data, HP):
    '''Display player score'''
    print("========== SCORE ==========")
    print("Player:", name)
    print("Final HP:", HP)
    print("Highest Record:HP =", saved_data[name]["Highest Record:HP"])
    print("Game Cleared =", saved_data[name]["Game Cleared"])
    print("Game Failed =", saved_data[name]["Game Failed"])
    print("===========================")

def save_game_data(saved_data):
    '''Save player record to SavedData.txt'''
    with open("SavedData.txt", "w", encoding="UTF-8") as f:
        for name in saved_data:
            f.write(name + ":\n")
            for key in saved_data[name]:
                f.write(key + " = " + str(saved_data[name][key]) + "\n")
            f.write("\n")

def show_introduction(file_name="Introduction.txt"):
    '''show introduction from Introduction.txt'''
    with open(file_name, "r", encoding="UTF-8") as f:
        introduction = f.read()
    print(introduction)
