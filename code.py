
import time
import sys
import random
import os
import msvcrt


# ==========================================
#             GAME VARIABLES
# ==========================================

PLAYER = ""
coins = 0
deliveries = 0


# ==========================================
#             KEYBOARD SYSTEM
# ==========================================

def clear_keyboard_buffer():
    while msvcrt.kbhit():
        msvcrt.getch()


def press_enter():

    clear_keyboard_buffer()

    print("\n[ Press ENTER to continue ]", flush=True)

    while True:
        if msvcrt.kbhit():
            key = msvcrt.getch()

            if key == b'\r':
                break

        time.sleep(0.01)

    time.sleep(0.3)
    clear_keyboard_buffer()


def safe_input(prompt):

    clear_keyboard_buffer()

    answer = input(prompt)

    time.sleep(0.3)
    clear_keyboard_buffer()

    return answer.strip()


# ==========================================
#             TEXT FUNCTIONS
# ==========================================

def type_text(text, speed=0.035):

    for character in text:
        sys.stdout.write(character)
        sys.stdout.flush()
        time.sleep(speed)

    print()


def slow_text(text):
    type_text(text, 0.07)


def glitch_text(text, flashes=5):

    symbols = "!@#$%&*?/\\"

    for _ in range(flashes):

        corrupted = "".join(
            random.choice(symbols) if random.random() < 0.3 else c
            for c in text
        )

        sys.stdout.write("\r" + corrupted)
        sys.stdout.flush()
        time.sleep(0.08)

    sys.stdout.write("\r" + text + " " * 10 + "\n")
    sys.stdout.flush()


def clear_screen():
    os.system("cls")


# ==========================================
#             GAME INTERFACE
# ==========================================

def show_status():

    print("\n" + "=" * 40)
    print("          CHRISTMAS DELIVERY")
    print("=" * 40)

    print(f"PLAYER: {PLAYER}")
    print(f"DELIVERIES: {deliveries}/10")
    print(f"COINS: {coins}")

    print("=" * 40 + "\n")


# ==========================================
#             CHOICE SYSTEM
# ==========================================

def get_choice(options):

    for number, option in enumerate(options, 1):
        type_text(f"{number}. {option}")

    while True:

        choice = safe_input("\nYour choice: ")

        if choice.isdigit():

            choice = int(choice)

            if 1 <= choice <= len(options):
                return choice

        type_text("Invalid choice! Try again.")


# ==========================================
#             SANTA'S WORKSHOP
# ==========================================

def starting():

    global PLAYER

    clear_screen()

    type_text("========================================")
    slow_text("          THE CHRISTMAS DELIVERY")
    type_text("========================================")

    press_enter()

    slow_text("Santa: HO! HO! HO!")
    type_text("Santa: Hey there! What's your name?")

    # NAME VALIDATION

    while True:

        PLAYER = safe_input("\nMy name is: ")

        if PLAYER:
            break

        type_text("Santa: Hmm... I didn't catch your name!")
        type_text("Santa: Please tell me your name.")

    type_text(f"\nSanta: Welcome, {PLAYER}!")

    press_enter()

    type_text("Santa: I have a very important problem...")
    type_text("Santa: I need someone to deliver 10 presents!")

    press_enter()

    type_text(f"{PLAYER}: Why can't you deliver them yourself?")

    type_text("Santa: I've caught a terrible cold!")
    type_text("Santa: I can barely move!")

    press_enter()

    type_text("Santa: Before you leave, what would you like to do?")

    choice = get_choice([
        "Inspect Santa's mysterious bag.",
        "Ask Santa about the reward.",
        "Ask Santa about the recipients.",
        "Accept the mission."
    ])

    if choice == 1:

        type_text("\nYou inspect the enormous red bag...")
        type_text("Santa: Careful! It's magical!")
        type_text("You notice ten glowing presents.")

    elif choice == 2:

        type_text(f"\n{PLAYER}: What's my reward?")
        type_text("Santa: 10 coins for every successful delivery!")
        type_text("Santa: And a SPECIAL Christmas gift at the end!")

    elif choice == 3:

        type_text(f"\n{PLAYER}: Who am I delivering these to?")
        type_text("Santa: Different people across the village.")
        type_text("Santa: Every house has its own surprise!")

    else:

        type_text(f"\n{PLAYER}: Let's get started!")

    press_enter()

    type_text("Santa: Excellent!")
    type_text("Santa: Your first destination is the snowy forest.")
    type_text(f"{PLAYER}: Got it, Santa!")

    press_enter()


# ==========================================
#             SNOWY FOREST
# ==========================================

def forest():

    global coins

    clear_screen()
    show_status()

    slow_text("You enter the snowy forest...")
    type_text("The wind blows through the trees.")
    type_text("Snow crunches beneath your feet.")

    press_enter()

    type_text("Suddenly, you notice something!")

    choice = get_choice([
        "Follow a mysterious glowing light.",
        "Walk along the main path.",
        "Investigate some footprints."
    ])

    if choice == 1:

        type_text("\nYou follow the glowing light...")
        type_text("It leads you to a small frozen pond.")
        type_text("You discover a shiny coin!")

        coins += 5

        type_text("You found 5 bonus coins!")

    elif choice == 2:

        type_text("\nYou continue along the main path.")
        type_text("You notice a sign pointing towards the village.")

    elif choice == 3:

        type_text("\nYou inspect the footprints.")
        type_text("They belong to a small animal.")
        type_text("A rabbit suddenly jumps out!")

    press_enter()

    type_text("You finally reach the first house...")

    press_enter()


# ==========================================
#             DELIVERY DATABASE
# ==========================================

houses = [

    {
        "name": "The Witch",
        "place": "a mysterious hut",
        "question": "13 * 15",
        "answer": "195"
    },

    {
        "name": "The Snowman",
        "place": "a snowy garden",
        "question": "24 + 38",
        "answer": "62"
    },

    {
        "name": "The Old Man",
        "place": "a wooden cottage",
        "question": "100 - 47",
        "answer": "53"
    },

    {
        "name": "The Little Elf",
        "place": "an elf workshop",
        "question": "12 * 12",
        "answer": "144"
    },

    {
        "name": "The Baker",
        "place": "a warm bakery",
        "question": "75 + 125",
        "answer": "200"
    },

    {
        "name": "The Explorer",
        "place": "a mountain cabin",
        "question": "144 / 12",
        "answer": "12"
    },

    {
        "name": "The Artist",
        "place": "a colorful house",
        "question": "19 * 5",
        "answer": "95"
    },

    {
        "name": "The Scientist",
        "place": "a research station",
        "question": "250 - 175",
        "answer": "75"
    },

    {
        "name": "The Little Girl",
        "place": "a tiny red house",
        "question": "15 * 8",
        "answer": "120"
    },

    {
        "name": "The Toymaker",
        "place": "a toy factory",
        "question": "500 / 10",
        "answer": "50"
    }

]


# ==========================================
#             DELIVERY SYSTEM
# ==========================================

def delivery(index):

    global coins, deliveries

    house = houses[index]

    clear_screen()
    show_status()

    type_text(f"DELIVERY {index + 1}/10")
    type_text(f"You reach {house['place']}...")

    press_enter()

    type_text(f"{PLAYER}: Hello! Christmas delivery!")
    type_text(f"{house['name']}: Oh! Is that for me?")

    press_enter()

    type_text(f"{house['name']}: Thank you!")
    type_text("Santa's Bag: Solve the challenge to release the present.")

    while True:

        user_answer = safe_input(
            f"\n{house['question']} = "
        )

        if not user_answer.isdigit():

            type_text("Please enter a valid number!")
            continue

        if user_answer == house["answer"]:

            type_text("\n* MAGICAL JINGLE SOUND *")
            type_text("YAY! YOU DELIVERED IT!")

            coins += 10
            deliveries += 1

            type_text("You earned 10 coins!")
            type_text(f"Total coins: {coins}")

            break

        else:

            type_text("\nWRONG ANSWER!")
            type_text("Santa's Bag: That is incorrect.")
            type_text("Try again!")

    press_enter()


# ==========================================
#             FINAL ENDING
# ==========================================

def ending():

    clear_screen()
    show_status()

    slow_text("You finally return to Santa's workshop...")

    press_enter()

    type_text("Santa: HO! HO! HO!")
    type_text(f"Santa: {PLAYER}! YOU DID IT!")
    type_text(f"Santa: You delivered all {deliveries} presents!")

    press_enter()

    type_text("Santa: Here is your payment!")
    type_text(f"FINAL COINS: {coins}")

    type_text("Santa: And now... your special Christmas gift!")

    press_enter()

    glitch_text("MERRY CHRISTMAS!!!", 8)

    press_enter()

    type_text("========================================")
    type_text("              GAME COMPLETE")
    type_text("========================================")

    type_text(f"Player: {PLAYER}")
    type_text(f"Deliveries: {deliveries}/10")
    type_text(f"Coins collected: {coins}")

    type_text("\nThank you for playing!")


# ==========================================
#             MAIN GAME
# ==========================================

def main():

    starting()

    forest()

    for index in range(len(houses)):
        delivery(index)

    ending()


# ==========================================
#             START GAME
# ==========================================

if __name__ == "__main__":

    try:
        main()

    except KeyboardInterrupt:

        print("\n\nGAME INTERRUPTED.")
        print("Thanks for playing THE CHRISTMAS DELIVERY!")
