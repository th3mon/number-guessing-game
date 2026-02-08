import random

MESSAGES = {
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
            min_val = int(input(MESSAGES["min"]))
            max_val = int(input(MESSAGES["max"]))

            return (random.randint(min_val, max_val), min_val, max_val)

        except Exception:
            print(MESSAGES["invalid"])


def get_number_to_guess() -> tuple[int, int, int]:
    while True:
        choice = input(MESSAGES["range"]).lower()

        if choice == "y":
            return get_number_to_guess_from_user()
        elif choice == "n":
            return (random.randint(1, 100), 1, 100)
        else:
            print(MESSAGES["invalid_choice"])


def game():
    print(MESSAGES["welcome"])
    attempts = 5
    number_to_guess, min_val, max_val = get_number_to_guess()

    while attempts > 0:
        try:
            guess = int(input(f"Guess number between {min_val} and {max_val}: "))

            if number_to_guess < guess:
                print(MESSAGES["high"])
                attempts -= 1
            elif number_to_guess > guess:
                print(MESSAGES["low"])
                attempts -= 1
            else:
                print(MESSAGES["congratulations"])
                break

            print(f"\nYou have {attempts} attempts left!")

        except Exception:
            print(MESSAGES["invalid"])

    if attempts <= 0:
        print(f"\n\nGame over!\nThe number was {number_to_guess}.")


if __name__ == "__main__":
    game()
