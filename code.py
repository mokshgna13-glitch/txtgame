import time
import sys
import random
import time
import sys


def type_text(text, speed=0.04):
    for character in text:
        sys.stdout.write(character)
        sys.stdout.flush()
        time.sleep(speed)
    print()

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


def press_enter():
    input("\nPress ENTER to continue...")


room = "starting"
coins = 0
game_running = True


while game_running:

    if room == "starting":

        type_text("================================", 0.02)
        time.sleep(0.5)

        glitch_text("       THE LAST SIGNAL", 5)
        time.sleep(0.5)

        type_text("================================", 0.02)

        time.sleep(1)

        press_enter()
        room = "chapter1"


    elif room == "chapter1":

        name = input("\nEnter your name: ").strip()

        type_text(f"\nWelcome, {name}.")
        time.sleep(0.8)

        type_text("You wake up on the cold floor of an abandoned research facility.")
        time.sleep(1)

        press_enter()

        type_text("Your head hurts....")
        type_text("The emergency lights flicker.....")
        type_text("The facility is silent....")

        time.sleep(1)
        press_enter()

        type_text("You find a computer terminal. Its screen displays:")
        time.sleep(0.5)

        type_text("             ....")
        type_text("             ....")
        time.sleep(0.5)

        glitch_text("SYSTEM REBOOTED.", 5)
        glitch_text("MEMORY CORRUPTED.", 5)
        glitch_text("ONE UNREAD MESSAGE.", 5)

        time.sleep(1)
        press_enter()

        type_text("You open it....")
        time.sleep(1)

        press_enter()

        type_text("DO NOT TRUST THE PERSON IN ROOM 07.", 0.07)

        time.sleep(0.8)

        type_text(".............")
        type_text(".............")

        time.sleep(1)
        press_enter()

        type_text("Suddenly, another message appears:")
        time.sleep(1)

        type_text("UNKNOWN: You're awake. Good.", 0.07)

        time.sleep(1)

        type_text("You Reply:")
        type_text("Choose Your Reply:-")
        type_text("1 - WHO ARE YOU?")
        type_text("2 - LET ME OUT!!!")

        # Next: Player reply choices
        answer = input("1 or 2: ")
        if answer == "1":
           type_text("1 - WHO ARE YOU?")
           room = "path1"

        if answer == 2:
            type_text("2 - What Do you want from me?")
            room = "path2"
            break

        if room == "path1":
            type_text("UNKNOWN: Someone who wants you alive.")

        if room == "path2":
            type_text("UNKNOWN: I just want you to be alive.")

        type_text("Then the terminal shuts down.")

        break
    break

      


            
