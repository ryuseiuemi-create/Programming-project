# Author: Elle Cho
# Date: 12.09
# Short description: ASCII Art for the group project

# =========================================================
# START OF THE GAME
# =========================================================
def show_title():
#Title screen: shown once when the game starts
    print(r"""
                          /\
                         /  \
                        /    \
                       /  /\  \
                      /  /  \  \
                     /  / () \  \
                    /__/______\__\
          ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
               FIND THE TREASURE IN
                THE PYRAMID TOMB
          ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    """)
def show_save_loaded(name):
#Shown when the player loads a previous save (Member 4)
    print(rf"""
        +-----------------------------+
        |   SAVE FILE LOADED          |
        |   Welcome back, {name:<12}|
        +-----------------------------+
    """)
# =========================================================
# STEP 1: STORY
# =========================================================
def show_character():
#The main character (archaeologist)
    print(r"""
             _____
            /_____\       <- explorer hat
            ( o o )
             \ - /
          ____|_|____
         /  |     |  \
            |     |    [=] <- notebook
            |_____|
            /     \
           /       \
    """)
def show_entrance():
#Step 1: the door of the pyramid
    print(r"""
          ____________________________
         |  ~~   ~~   ~~   ~~   ~~   |
         |   ______________________  |
         |  |   ONLY THE WISE      | |
         |  |   WILL LEAVE ALIVE   | |
         |  |______________________| |
         |___________|    |__________|
                     |    |
         ............|    |............
    """)
# =========================================================
# STEP 2: LAMP (Mad Libs puzzle)
# =========================================================
def show_wall_puzzle():
#Step 2: the wall where the Mad Libs sentence appears
    print(r"""
         ##################################
         #   ~  THE WALL SPEAKS ...  ~    #
         #   Fill in the missing word     #
         #            ______              #
         ##################################
    """)
def show_lamp():
#Step 2 success: the player gets the Lamp
    print(r"""
                  (
                   )
                  (_)
              ____| |____
             (___________)>
                \_____/
                /_____\
          You found the LAMP!
    """)
# =========================================================
# STEP 3: STONE TABLET
# =========================================================
def show_tablet(code="52 49 51"):
#Step 3: the stone tablet with a secret code.
# Member 3 can pass a different code, e.g. show_tablet("53 50 54")
    print(rf"""
          _____________________________
         /                             \
        |   1=49  2=50  3=51            |
        |   4=52  5=53  6=54            |
        |                               |
        |   SECRET CODE: {code:<15}|
        |_______________________________|
    """)
def show_number_chart():
#Step 3 hint: prints numbers 0-9 and their ASCII codes with a for loop
    print("+------ NUMBER CHART ------+")
    for number in range(10):
        character = str(number)
        print(f"   '{character}' = {ord(character)}")
    print("+--------------------------+")
def show_stone_tablet_found():
#Step 3 success: the player gets the Stone Tablet
    print(r"""
           _______________
          /  ~  <>  ~  () \
         |  ()  ~  <>  ~   |
         |  ~  <>  ()  ~   |
         |_________________|
       You got the STONE TABLET!
    """)
# =========================================================
# STEP 4: TREASURE DOOR (reacts to the inventory)
# =========================================================
def show_door(inventory):
#Step 4: the door looks different depending on the items you have
    if "Magic Lamp" not in inventory:
        print(r"""
          . . . . . . . . . . . . .
          .                       .
          .     It is too dark.   .
          .   You cannot see the  .
          .         door.         .
          . . . . . . . . . . . . .
        """)
    elif "Stone Tablet" not in inventory:
        print(r"""
           _____________________
          |  ________________  |
          | |  ?? ?? ?? ??   | |
          | | You can't read | |
          | |   the lock...  | |
          | |________________| |
          |____________________|
        """)
    else:
        print(r"""
           _____________________
          |  ________________  |
          | |  ( )      ( )  | |
          | |  0101  0011    | |
          | |  [ PASSWORD ]  | |
          | |________________| |
          |____________________|
        """)
def show_treasure():
#Step 4 success: the treasure
    print(r"""
              ___________________
             /  $   *   $   *    /|
            /___________________/ |
           |  ___   ___   ___  |  |
           | | $ | | * | | $ | | /
           |___________________|/
          YOU FOUND THE TREASURE!
    """)
# =========================================================
# ENDINGS
# =========================================================
def show_game_over():
    """Health is 0"""
    print(r"""
             _______
            /       \
           |  X   X  |
           |    ^    |
            \  ===  /
             |_____|
           GAME  OVER
    """)
def show_victory():
#The player escapes with the treasure
    print(r"""
         \   |   /
          \  |  /       * * * * * * * *
        --- (O) ---       YOU ESCAPED!
          /  |  \       * * * * * * * *
         /   |   \
    """)
def show_goodbye():
#The player typed 'exit game'
    print(r"""
        +----------------------------+
        |  Game closed.              |
        |  Your progress is saved.   |
        |  See you next time!        |
        +----------------------------+
    """)

