import random

messages = {
    "welcome": "Welcome Player in Number Guessing Game!",
    "range": "Do you want to establish the range of numbers? (y/n) ",
    "invalid_choice": "Invalid choice!",
    "invalid": "Please enter valid number.",
    "min": "Put min number: ",
    "max": "Put max number: ",
    "low": "Too low!",
    "high": "Too high!",
    "congratulations": "Congratulations! You guessed the number.",
}


def get_number_to_guess_from_user() -> tuple[int, int, int]:
    while True:
        try:
            min = int(input(messages.get("min")))
            max = int(input(messages.get("max")))

            return (random.randint(min, max), min, max)

        except Exception:
            print(messages.get("invalid"))


def get_number_to_guess() -> tuple[int, int, int]:
    while True:
        choice = input(messages.get("range")).lower()

        if choice == "y":
            return get_number_to_guess_from_user()
        elif choice == "n":
            return (random.randint(1, 100), 1, 100)
        else:
            print(messages.get("invalid_choice"))


def game():
    print(messages.get("welcome"))
    attempts = 5
    number_to_guess, min, max = get_number_to_guess()

    while attempts > 0:
        try:
            guess = int(input(f"Guess number between {min} and {max}: "))

            if number_to_guess < guess:
                print(messages.get("high"))
                attempts -= 1
            elif number_to_guess > guess:
                print(messages.get("low"))
                attempts -= 1
            else:
                print(messages.get("congratulations"))
                break

            print(f"\nYou have {attempts} attempts left!")

        except Exception:
            print(messages.get("invalid"))

    if attempts <= 0:
        print(f"\n\nGame over!\nThe number was {number_to_guess}.")


if __name__ == "__main__":
    game()
