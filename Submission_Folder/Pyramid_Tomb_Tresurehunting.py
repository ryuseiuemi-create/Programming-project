from Treasure_Deciphering import*
from stone_tablet import*
from Medgame import*
from Health_Bar_Inventory import*
from ASCII_art import*

while True:
    HP = 100
    inventory = []
    key_list = treasure_keys()
    show_title()
    show_introduction()
    name = input("Enter your name!: ")
    match = player_check(name)
    saved_data = load_saved_data()

    inherit_choice = inherit_record(name, match, saved_data)
    show_character()
    show_entrance()

    HP, inventory = chapter_2(HP, inventory)
    if HP > 0 and "Magic Lamp" in inventory:
        print(f"You earned a Lamp! You see a number {key_list[0]} on the back!")
        HP, inventory, exit_requested = stoneTabletPuzzle(HP, inventory)
    
    if HP > 0 and "Stone Tablet" in inventory:
        print(f"You earned a Stone Tablet! You see a number {key_list[1]} on the back!")
        print("Some kind of code is written on the Stone Tablet: 1 = 49, 2 = 50, 3 = 51, 4 = 52, 5 = 53, 6 = 54")
    
    if HP > 0 and "Magic Lamp" in inventory and "Stone Tablet" in inventory:
        HP, inventory = unlock_treasure_door(key_list, HP, inventory)

    if HP <= 0:
        show_game_over()

    elif all(item in inventory for item in ["Magic Lamp", "Stone Tablet", "Treasure"]):
        show_victory()
        
    saved_data = update_record(name, saved_data, HP, inherit_choice)

    show_score(name, saved_data, HP)
    save_game_data(saved_data)

    if ask_replay() == "exit game":
        break
        
