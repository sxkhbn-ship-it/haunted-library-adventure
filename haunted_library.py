"""A small, text-based choose-your-own-adventure game."""


def choose(prompt):
    """Ask the player to choose 1, 2, or 3."""
    while True:
        answer = input(prompt).strip()
        if answer in {"1", "2", "3"}:
            return answer
        print("Please type 1, 2, or 3.")


def show_inventory(inventory):
    if inventory:
        print("You are carrying: " + ", ".join(sorted(inventory)))
    else:
        print("You aren't carrying anything yet.")


def play_game():
    inventory = set()

    print("\n" + "=" * 48)
    print("          THE HAUNTED LIBRARY")
    print("=" * 48)
    print(
        "\nRain lashes the windows of the old library. The front door "
        "slams shut behind you, and somewhere in the dark, a book falls "
        "from a shelf."
    )

    # The player can collect both useful items before moving on.
    while True:
        print("\nYou stand in the entrance hall.")
        show_inventory(inventory)
        print("1. Take the brass key from the reception desk.")
        print("2. Take the candle from the wall sconce.")
        print("3. Enter the shadowy stacks.")

        answer = choose("> ")

        if answer == "1":
            if "brass key" in inventory:
                print("You already have the brass key.")
            else:
                inventory.add("brass key")
                print("You pocket the brass key. It is cold to the touch.")
        elif answer == "2":
            if "candle" in inventory:
                print("You already have the candle.")
            else:
                inventory.add("candle")
                print("The candle sputters to life with a pale blue flame.")
        else:
            break

    print(
        "\nThe stacks stretch away in every direction. Their shelves "
        "creak, though there is no wind."
    )

    print("\nWhat will you do?")
    print("1. Use the candle to search for the hidden archive.")
    print("2. Follow a whisper deeper into the library.")
    print("3. Run for the front entrance.")

    answer = choose("> ")

    if answer == "1":
        if "candle" not in inventory:
            print(
                "\nYou feel along the shelves in the darkness. Something "
                "grabs your wrist and drags you between the books."
            )
            print("\nENDING: LOSE — The library keeps you.")
            return

        print(
            "\nThe candlelight reveals a silver bookmark wedged between "
            "two books. When you pull it free, a hidden door swings open."
        )
        inventory.add("silver bookmark")
        print("You step into the forbidden archive.")

    elif answer == "2":
        print(
            "\nThe whisper leads you to a dusty reading room. On a table "
            "rests a small silver bell."
        )
        inventory.add("silver bell")
        print("You take the bell and enter the forbidden archive.")

    else:
        if "brass key" in inventory:
            print(
                "\nYou race to the front entrance and turn the brass key "
                "in the lock. The door opens, and you escape into the rain."
            )
            print("\nENDING: ESCAPE — You leave the haunted library behind.")
        else:
            print(
                "\nYou tug at the front door, but it is locked. Footsteps "
                "approach from the stacks. The handle turns by itself."
            )
            print("\nENDING: LOSE — The library keeps you.")
        return

    show_inventory(inventory)
    print("\nThe archive's books begin to whisper your name.")
    print("1. Read the ancient book on the lectern.")
    print("2. Ring the silver bell.")
    print("3. Flee through the front entrance.")

    answer = choose("> ")

    if answer == "1":
        if "silver bookmark" in inventory:
            print(
                "\nThe bookmark glows as you open the book. Its final "
                "words break the library's curse, and the ghosts fade "
                "into warm motes of light."
            )
            print("\nENDING: WIN — You break the haunting!")
        else:
            print(
                "\nThe letters crawl off the page and coil around your "
                "hands. The archive door slams shut."
            )
            print("\nENDING: LOSE — The book claims another reader.")

    elif answer == "2":
        if "silver bell" in inventory:
            print(
                "\nThe bell rings with a clear, bright note. The whispers "
                "stop. A ghostly librarian bows and shows you the way out."
            )
            print("\nENDING: WIN — You free the library's lost spirits!")
        else:
            print(
                "\nThere is no bell to ring. The whispers rise into a "
                "scream, and the shadows close in."
            )
            print("\nENDING: LOSE — The library keeps you.")

    else:
        if "brass key" in inventory:
            print(
                "\nYou race back to the entrance and unlock the door. "
                "Behind you, the library falls silent as you escape."
            )
            print("\nENDING: ESCAPE — You make it out alive.")
        else:
            print(
                "\nThe entrance is locked. The footsteps behind you "
                "stop just outside the archive."
            )
            print("\nENDING: LOSE — The library keeps you.")


def main():
    print("Welcome, brave reader!")
    while True:
        play_game()
        again = input("\nWould you like to play again? (y/n) ").strip().lower()
        while again not in {"y", "yes", "n", "no"}:
            again = input("Please type y or n: ").strip().lower()
        if again in {"n", "no"}:
            print("\nThanks for playing. Keep an eye on the bookshelves!")
            break


if __name__ == "__main__":
    main()
