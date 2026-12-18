from Health_Bar_Inventory import*
from ASCII_art import*

def chapter_2(health, inventory):
      
    print("===================================")
    print(" Chapter 2 Solve the Puzzle to get the lamp")
    print("===================================")
    get_player_input("Press ENTER to start...", health, inventory)
    print("")

    print("The pyramid is dark and difficult to see through. However, a message on the wall reveals that a magical"
          " lamp exists to guide you to the hidden treasure.")
    print("However theres many traps towards the lamp, and you must answer some questions or else a hidden trap will operate to kill you")
    get_player_input("Press ENTER to continue...", health, inventory)

    print("")
    print("Mission:")
    print("Solve the 12 questions to obtain the lamp.")
    print("Use the lamp to discover the treasure hidden inside the pyramid!")
    print("")

    get_player_input("Press ENTER to continue...", health, inventory)

    # INITIALIZE HP AND INVENTORY

    show_health_bar(health)
    show_inventory(inventory)

    print("Each incorrect answer costs you 20 HP.")
    print("0 HP means you have died.")
    print("Type 'help' anytime to check your health and inventory.")
    print("")

    get_player_input("Press ENTER to continue...", health, inventory)

    # NOUN QUESTIONS

    print("========== NOUNS ==========")
    print("A noun is a person, place, animal, or thing.")

    answer = get_player_input("Q1. What is the capital city of Egypt? ", health, inventory)

    if answer.lower() == "cairo":
        print("Correct!")
        noun_1 = "Cairo"

    elif answer.lower() == "skip":
        print("You skipped the question!")
        print("The correct answer was Cairo.")
        noun_1 = "Cairo"

    else:
        print("Wrong! The answer was Cairo. You just got hit by a poison arrow!")
        health = take_damage(health)
        noun_1 = "Cairo"

    print("HP:", health)
    print("")

    if health > 0:
        answer = get_player_input("Q2. What is the largest planet in our solar system? ", health, inventory)

        if answer.lower() == "jupiter":
            print("Correct!")
            noun_2 = "jupiter"
        else:
            print("Wrong! The answer was Jupiter. You took a bullet shot from the trap. NOW YOUR BLEEDING")
            health = take_damage(health)
            noun_2 = "jupiter"

        print("HP:", health)
        print("")

    if health > 0:
        answer = get_player_input("Q3. What animal is traditionally called the king of the jungle? ", health, inventory)

        if answer.lower() == "lion":
            print("Correct!")
            noun_3 = "lion"
        else:
            print("Wrong! The answer was lion. YOU GOT STABBED BY AN ARROW MADE BY LION TEETH")
            health = take_damage(health)
            noun_3 = "lion"

        print("HP:", health)
        print("")

    # ADJECTIVE QUESTIONS

    if health > 0:
        print("========== ADJECTIVES ==========")
        print("An adjective describes a noun.")
        print("")

        answer = get_player_input("Q4. What is the opposite of hot? ", health, inventory)

        if answer.lower() == "cold":
            print("Correct!")
            adjective_1 = "cold"
        else:
            print("Wrong! The answer was cold.")
            health = take_damage(health)
            adjective_1 = "cold"

        print("HP:", health)
        print("")

    if health > 0:
        answer = get_player_input("Q5. What word describes someone who is not afraid? ", health, inventory)

        if answer.lower() == "brave":
            print("Correct!")
            adjective_2 = "brave"
        else:
            print("Wrong! The answer was brave.")
            health = take_damage(health)
            adjective_2 = "brave"

        print("HP:", health)
        print("")

    if health > 0:
        answer = get_player_input("Q6. What is the opposite of tiny? ", health, inventory)

        if answer.lower() == "huge":
            print("Correct!")
            adjective_3 = "huge"
        else:
            print("Wrong! The answer was huge.")
            health = take_damage(health)
            adjective_3 = "huge"

        print("HP:", health)
        print("")

    # VERB QUESTIONS

    if health > 0:
        print("========== VERBS ==========")
        print("A verb describes an action or state.")
        print("")

        answer = get_player_input("Q7. What do you do when you move faster than walking? ", health, inventory)

        if answer.lower() == "run":
            print("Correct!")
            verb_1 = "run"
        else:
            print("Wrong! The answer was run.")
            health = take_damage(health)
            verb_1 = "run"

        print("HP:", health)
        print("")

    if health > 0:
        answer = get_player_input("Q8. What do you do to a door to allow yourself to enter? ", health, inventory)

        if answer.lower() == "open":
            print("Correct!")
            verb_2 = "open"
        else:
            print("Wrong! The answer was open.")
            health = take_damage(health)
            verb_2 = "open"

        print("HP:", health)
        print("")

    if health > 0:
        answer = get_player_input("Q9. What do you do when you consume food? ", health, inventory)

        if answer.lower() == "eat":
            print("Correct!")
            verb_3 = "eat"
        else:
            print("Wrong! The answer was eat.")
            health = take_damage(health)
            verb_3 = "eat"

        print("HP:", health)
        print("")

    # ADVERB QUESTIONS

    if health > 0:
        print("========== ADVERBS ==========")
        print("An adverb describes how an action happens.")
        print("")

        answer = get_player_input("Q10. How do you move if you make almost no noise? ", health, inventory)

        if answer.lower() == "quietly":
            print("Correct!")
            adverb_1 = "quietly"
        else:
            print("Wrong! The answer was quietly.")
            health = take_damage(health)
            adverb_1 = "quietly"

        print("HP:", health)
        print("")

    if health > 0:
        answer = get_player_input("Q11. How do you move if you are not moving fast? ", health, inventory)

        if answer.lower() == "slowly":
            print("Correct!")
            adverb_2 = "slowly"
        else:
            print("Wrong! The answer was slowly.")
            health = take_damage(health)
            adverb_2 = "slowly"

        print("HP:", health)
        print("")

    if health > 0:
        answer = get_player_input("Q12. How do you do something if you pay close attention to every detail? ", health, inventory)

        if answer.lower() == "carefully":
            print("Correct!")
            adverb_3 = "carefully"
        else:
            print("Wrong! The answer was carefully.")
            health = take_damage(health)
            adverb_3 = "carefully"

        print("HP:", health)
        print("")

    # GAME RESULT

    print("===================================")

    if health <= 0:

        print("GAME OVER! YOU DIED NO ONE REMEMBERS YOU!!!")
        print("You ran out of HP and could not find the magic lamp, and got killed by the traps. Better luck next time...")

    else:

        print("Congratulations!")
        print("You found the hidden message to get the lamp")
        print("Your final HP:", health)
        print("")

        print("Choose a story to find out the hidden message:")
        print("1, 2, or 3")

        # STORY SELECTION

        while True:
            story_choice = get_player_input("Enter a number: ", health, inventory)

            if story_choice in ["1", "2", "3"]:
                p_random_number_in_3 = int(story_choice)
                break
            else:
                print("Please enter 1, 2, or 3.")

        if p_random_number_in_3 == 1:

            print("")
            print("========== STORY 1 ==========")
            print("The", adjective_1, noun_1, "entered the pyramid.")
            print("It decided to", verb_1, "towards a", adjective_2, noun_2, ".")
            print("The", noun_3, "watched", adverb_1, "as the treasure appeared.")

        elif p_random_number_in_3 == 2:

            print("")
            print("========== STORY 2 ==========")
            print("Inside the pyramid, a", adjective_3, noun_3, "appeared.")
            print("It began to", verb_2, "the door", adverb_2, ".")
            print("Suddenly, the", adjective_1, noun_1, "started to", verb_3, "!")

        else:

            print("")
            print("========== STORY 3 ==========")
            print("A", adjective_2, noun_2, "was waiting inside the pyramid.")
            print("The", noun_1, "decided to", verb_1, "very", adverb_3, ".")
            print("At last, the", adjective_3, noun_3, "revealed the treasure!")

        # GET THE MAGIC LAMP

        print("")
        get_player_input("Press ENTER to continue...", health, inventory)

        print("The gate opened for the hidden lamp.")

        print("")
        print("You discovered a mysterious lamp!")

        if "Magic Lamp" not in inventory:
            inventory.append("Magic Lamp")

        save_inventory(inventory)

        print("========== INVENTORY ==========")
        show_inventory(inventory)

        print("========== GAME END ==========")

    return health, inventory
