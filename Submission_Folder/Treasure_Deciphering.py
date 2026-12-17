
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

def player_check():
    '''Check the players play history'''
    while True:
        player_check = input("Have you played this game on this device before? (y/n): ")
        match = 0
        if player_check == "y":
            with open("SavedData.txt", "r", encoding = "UTF-8") as player_history:
                for line in player_history:
                    if name in line:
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

def read_hp():
    '''Read the HP from Status.txt'''
    record = []
    with open("Status.txt", "r", encoding="UTF-8") as history:
        for line in history:
            if line.strip():
                record.append(line.strip())
    HP = int(record[-1].split("=")[1].strip())
    return HP

def deduct_hp():
    '''Subtract 10 HP and update Status.txt'''
    with open("Status.txt", "r", encoding="UTF-8") as status:
        record = status.readlines()

    for i in range(len(record) - 1, -1, -1):
        if record[i].strip():
            key, value = record[i].split("=", 1)
            HP = int(value.strip())
            HP -= 10
            record[i] = f"{key.strip()} = {HP}\n"
            break

    with open("Status.txt", "w", encoding="UTF-8") as status:
        status.writelines(record)

def unlock_treasure_door(key_list):
    '''Check the passcode and unlock the treasure door'''
    while True:
        treasure_door_guess = input("Enter a passcode: ")

        if key_list[2] == treasure_door_guess:
            print("Passcode match!")
            print("You claimed a treasure! You Win!")
            break
        else:
            print("The door did not open... Try again!")
            print("-10 HP")
            deduct_hp()

def ask_replay():
    '''Ask whether the player wants to play again'''
    while True:
        continue_decision = input("Would you like to try again? y/n: ")

        if continue_decision == "n":
            print("Thank you for playing this game! See you next time!")
            return False

        elif continue_decision == "y":
            return True

        else:
            print("Invalid input! Please choose y or n!")
