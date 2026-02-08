import random

messages = {
    "question": "Guess number between 1 and 100: ",
    "invalid": "Please enter valid number.",
    "congratulations": "Congratulations! You guessed the number.",
    "low": "Too low!",
    "high": "Too high!",
}

number_to_guess = random.randint(1, 100)

while True:
    try:
        guess = int(input(messages.get("question")))

        if number_to_guess < guess:
            print(messages.get("high"))
        elif number_to_guess > guess:
            print(messages.get("low"))
        else:
            print(messages.get("congratulations"))
            break
    except Exception:
        print(messages.get("invalid"))
