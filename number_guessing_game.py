import random
from typing import Callable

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

InputFn = Callable[[str], str]
OutputFn = Callable[[str], None]
RandIntFn = Callable[[int, int], int]


def get_number_to_guess_from_user(
    input_fn: InputFn = input,
    output_fn: OutputFn = print,
    randint_fn: RandIntFn = random.randint,
) -> tuple[int, int, int]:
    while True:
        try:
            min_val = int(input_fn(MESSAGES["min"]))
            max_val = int(input_fn(MESSAGES["max"]))

            return (randint_fn(min_val, max_val), min_val, max_val)
        except Exception:
            output_fn(MESSAGES["invalid"])


def get_number_to_guess(
    input_fn: InputFn = input,
    output_fn: OutputFn = print,
    randint_fn: RandIntFn = random.randint,
) -> tuple[int, int, int]:
    while True:
        choice = input_fn(MESSAGES["range"]).lower()

        if choice == "y":
            return get_number_to_guess_from_user(input_fn, output_fn, randint_fn)
        if choice == "n":
            return (randint_fn(1, 100), 1, 100)

        output_fn(MESSAGES["invalid_choice"])


def game(
    input_fn: InputFn = input,
    output_fn: OutputFn = print,
    randint_fn: RandIntFn = random.randint,
) -> None:
    output_fn(MESSAGES["welcome"])
    attempts = 5
    number_to_guess, min_val, max_val = get_number_to_guess(
        input_fn, output_fn, randint_fn
    )

    while attempts > 0:
        try:
            guess = int(input_fn(f"Guess number between {min_val} and {max_val}: "))

            if number_to_guess < guess:
                output_fn(MESSAGES["high"])
                attempts -= 1
            elif number_to_guess > guess:
                output_fn(MESSAGES["low"])
                attempts -= 1
            else:
                output_fn(MESSAGES["congratulations"])
                return

            output_fn(f"\nYou have {attempts} attempts left!")

        except Exception:
            output_fn(MESSAGES["invalid"])

    output_fn(f"\n\nGame over!\nThe number was {number_to_guess}.")


if __name__ == "__main__":
    game()
