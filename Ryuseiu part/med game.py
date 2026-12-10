# Author: Ryusei Uemi
# Date: 2026/12/08
# short description: Make a Mad lib game

import os
import sys

while True:
    # Reset starting state at the beginning of every run
     health = 100
    inventory = []

    print("===================================")
        print(" Chapter 2 Solve the Puzzle to get the lamp")
        print("===================================")
        input("Press ENTER to start...")
        print("")

        import os

        print("The pyramid is dark and difficult to see through. However, a message on the wall reveals that a magical"
              " lamp exists to guide you to the hidden treasure.")
        print("However theres many traps towards the lamp, and you must answer some questions or else a hidden trap will operate to kill you")
        input("Press ENTER to continue...")

        os.system("cls")

        print("")
        print("Mission:")
        print("Solve the 12  questions to obtain the lamp.")
        print("Use the lamp to discover the treasure hidden inside the pyramid!")
        print("")

        input("Press ENTER to continue...")
        health = 100

        print("You have", health, "HP.")
        print("Your inventory is empty.Each incorrect answer costs you 20 HP. and 0 HP means you have died.")
        print("")
        input("Press ENTER to continue...")

        # NOUN QUESTIONS
        print("========== NOUNS ==========")
        print("A noun is a person, place, animal, or thing.")
        answer = input("Q1. What is the capital city of Egypt? ")
        if answer == "cairo":
            print("Correct!")
            noun_1 = answer

        elif answer.lower() == "skip":
            print("You skipped the question!")
            print("The correct answer was Cairo.")
            noun_1 = "cairo"

        else:
            print("Wrong! The answer was Cairo. you just got hit by an posion arrow!")
            health = health - 20
            noun_1 = "cairo"

        print("HP:", health)
        print("")

        if health > 0:
            answer = input("Q2. What is the largest planet in our solar system? ")
            if answer == "jupiter":
                print("Correct!")
                noun_2 = answer
            else:
                print("Wrong! The answer was jupiter. You took a bullet shot from the trap. NOW YOUR BLEEDING")
                health = health - 20
                noun_2 = "jupiter"

            print("HP:", health)
            print("")

        if health > 0:
            answer = input("Q3. What animal is traditionally called the king of the jungle? ")
            if answer == "lion":
                print("Correct!")
                noun_3 = answer
            else:
                print("Wrong! The answer was lion. YOU GOT STABBED BY AN ARROW MADE BY LION TEETH")
                health = health - 20
                noun_3 = "lion"

            print("HP:", health)
            print("")

        # ADJECTIVE QUESTIONS
        if health > 0:
            print("========== ADJECTIVES ==========")
            print("An adjective describes a noun.")
            print("")
            answer = input("Q4. What is the opposite of hot? ")
            if answer == "cold":
                print("Correct!")
                adjective_1 = answer
            else:
                print("Wrong! The answer was cold.")
                health = health - 20
                adjective_1 = "cold"

            print("HP:", health)
            print("")

        if health > 0:
            answer = input("Q5. What word describes someone who is not afraid? ")
            if answer == "brave":
                print("Correct!")
                adjective_2 = answer
            else:
                print("Wrong! The answer was brave.")
                health = health - 20
                adjective_2 = "brave"

            print("HP:", health)
            print("")

        if health > 0:
            answer = input("Q6. What is the opposite of tiny? ")
            if answer == "huge":
                print("Correct!")
                adjective_3 = answer
            else:
                print("Wrong! The answer was huge.")
                health = health - 20
                adjective_3 = "huge"

            print("HP:", health)
            print("")

        # VERB QUESTIONS
        if health > 0:
            print("========== VERBS ==========")
            print("A verb describes an action or state.")
            print("")

            answer = input("Q7. What do you do when you move faster than walking? ")
            if answer == "run":
                print("Correct!")
                verb_1 = answer
            else:
                print("Wrong! The answer was run.")
                health = health - 20
                verb_1 = "run"

            print("HP:", health)
            print("")

        if health > 0:
            answer = input("Q8. What do you do to a door to allow yourself to enter? ")
            if answer == "open":
                print("Correct!")
                verb_2 = answer
            else:
                print("Wrong! The answer was open.")
                health = health - 20
                verb_2 = "open"

            print("HP:", health)
            print("")

        if health > 0:
            answer = input("Q9. What do you do when you consume food? ")
            if answer == "eat":
                print("Correct!")
                verb_3 = answer
            else:
                print("Wrong! The answer was eat.")
                health = health - 20
                verb_3 = "eat"

            print("HP:", health)
            print("")

        # ADVERB QUESTIONS
        if health > 0:
            print("========== ADVERBS ==========")
            print("An adverb describes how an action happens.")
            print("")

            answer = input("Q10. How do you move if you make almost no noise? ")
            if answer == "quietly":
                print("Correct!")
                adverb_1 = answer
            else:
                print("Wrong! The answer was quietly.")
                health = health - 20
                adverb_1 = "quietly"

            print("HP:", health)
            print("")

        if health > 0:
            answer = input("Q11. How do you move if you are not moving fast? ")
            if answer == "slowly":
                print("Correct!")
                adverb_2 = answer
            else:
                print("Wrong! The answer was slowly.")
                health = health - 20
                adverb_2 = "slowly"

            print("HP:", health)
            print("")

        if health > 0:
            answer = input("Q12. How do you do something if you pay close attention to every detail? ")
            if answer == "carefully":
                print("Correct!")
                adverb_3 = answer
            else:
                print("Wrong! The answer was carefully.")
                health = health - 20
                adverb_3 = "carefully"

            print("HP:", health)
            print("")

 # GAME RESULT
print("===================================")


        if health <= 0:
            print("GAME OVER! YOU DIED NO ONE REMEMBERS YOU!!!")
            print("You ran out of HP and could not find the magic lamp, and got killed by the traps. Better luck next time...")

            play_again = input("\nDo you want to start over? (y/n): ").strip().lower()
            if play_again == "n":
                print("Closing system. Goodbye!")
                sys.exit()
            elif play_again != "y":
                print("Thanks for playing!")
                break
        else:
            print("Congratulations!")
            print("You found the hidden message to get the lamp")
            print("Your final HP:", health)
            print("")

            print("Choose a story to find out the hidden message:")
            print("1, 2, or 3")

            p_random_number_in_3 = int(input("Enter a number: ")) % 3 + 1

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

        print("")
        input("Press ENTER to continue...")
        print("the gate opened for the hidden lamp.")

        print("")
        print("You discovered a mysterious lamp!")
        inventory.append("Magic Lamp")

        print("========== INVENTORY ==========")
        print("You collected:", inventory)
        break

print("========== GAME END ==========")