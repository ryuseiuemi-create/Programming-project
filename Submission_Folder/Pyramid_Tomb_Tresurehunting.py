from Submission_Folder import stone_tablet
from Treasure_Deciphering import (
    treasure_keys, load_saved_data, player_check, inherit_record,
    unlock_treasure_door, read_hp, update_record, show_score,
    save_game_data, ask_replay
)
from stone_tablet import stoneTabletPuzzle
from Medgame import lamp_puzzle
from Health_Bar_Inventory import GameExit, save_status
from ASCII_art import (
    show_title, show_character, show_entrance, show_save_loaded,
    show_door, show_treasure, show_game_over, show_victory, show_goodbye
)

while True:
    key_list = treasure_keys()
    name = input("Enter your name!: ")
    match = player_check()
    saved_data = load_saved_data()

    inherit_choice = inherit_record(name, match, saved_data)

    print(f"You earned a Lamp! You see a number {key_list[0]} on the back!")
    print(f"You earned a Stone Tablet! You see a number {key_list[1]} on the back!")
    print("Some kind of code is written on the Stone Tablet: 1 = 49, 2 = 50, 3 = 51, 4 = 52, 5 = 53, 6 = 54")

    unlock_treasure_door(key_list)

    HP = read_hp()

    saved_data = update_record(name, saved_data, HP, inherit_choice)

    show_score(name, saved_data, HP)
    save_game_data(saved_data)

    if ask_replay() == False:
        break
