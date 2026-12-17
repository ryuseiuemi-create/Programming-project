#Health, Inventory, and Help System

hp = 100
status_file = "status.txt"


# Reads items from a text file using 'with open'
def load_inventory(file_name="status.txt"):
    items = []
    with open(file_name, "r", encoding="UTF-8") as f:
        lines = f.readlines()

    for line in lines:
        item = line.strip()
        if item != "" and item != "Empty":
            if item not in items:
                items.append(item)
    return items


# Saves the current inventory list to status.txt.
def save_inventory(inventory, filename="status.txt"):
    with open(filename, "w", encoding="UTF-8") as f:
        if len(inventory) == 0:
            f.write("Empty") #If there is no item then write Empty
        else:
            for item in inventory:
                f.write(item + "\n") # Add item and space between next item


inventory = load_inventory(status_file)


# Displays the current HP as a visual bar and numeric value (0 to 100).
def show_health_bar(hp, max_hp=100):
    if hp < 0:
        hp = 0
    if hp > max_hp:
        hp = max_hp
    filled = hp // 10
    empty = (max_hp // 10) - filled
    bar = "#" * filled + "-" * empty
    print("HP: [" + bar + "] " + str(hp) + "/" + str(max_hp))


# Reduces HP by 20 upon failure, prevents negative values, and shows the updated bar.
def take_damage(hp, max_hp=100):
    hp = hp - 20
    if hp < 0:
        hp = 0
    show_health_bar(hp, max_hp)
    return hp


# Prints all items currently stored in the player's inventory list.
def show_inventory(inventory):
    print("--- INVENTORY ---")
    if len(inventory) == 0:
        print("Empty")
    else:
        for item in inventory:
            print("- " + item)
    print("-----------------")


# Displays both the current health bar and inventory list when 'help' is triggered.
def show_help(hp, inventory):
    print("\n================ HELP ================")
    print("Type 'help' anytime to check your health and inventory.")
    show_health_bar(hp)
    show_inventory(inventory)
    print("======================================\n")


# Replaces standard input() so typing 'help' shows status and re-asks the prompt.
def get_player_input(prompt_text, hp, inventory):
    while True:
        user_input = input(prompt_text).strip()
        if user_input.lower() == "help":
            show_help(hp, inventory)
        else:
            return user_input
